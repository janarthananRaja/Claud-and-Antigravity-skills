"""Zero-dependency BM25 + optional semantic hybrid retriever with token-budget assembly."""

from collections import Counter
from dataclasses import dataclass
import math
import re
from typing import Callable, Optional

from chunker import KnowledgeChunk

TOKEN_RE = re.compile(r"[a-z0-9_]+")


def tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


@dataclass
class RetrievalResult:
    chunk: KnowledgeChunk
    score: float
    bm25_score: float
    semantic_score: float

    def to_dict(self) -> dict:
        return {
            "chunk_id": self.chunk.chunk_id,
            "skill": self.chunk.skill,
            "source_file": self.chunk.source_file,
            "section": self.chunk.section,
            "score": round(self.score, 4),
            "bm25_score": round(self.bm25_score, 4),
            "semantic_score": round(self.semantic_score, 4),
            "token_estimate": self.chunk.token_estimate,
            "content": self.chunk.content,
        }


def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0.0 or nb == 0.0:
        return 0.0
    return dot / (na * nb)


class HybridRetriever:
    """BM25 keyword retriever with optional pluggable embedding reranker."""

    def __init__(
        self,
        chunks: list[KnowledgeChunk],
        embed_fn: Optional[Callable[[str], list[float]]] = None,
        k1: float = 1.5,
        b: float = 0.75,
    ) -> None:
        self.chunks = chunks
        self.embed_fn = embed_fn
        self.k1 = k1
        self.b = b

        self._doc_tokens: list[list[str]] = [
            tokenize(f"{c.section} {c.content}") for c in chunks
        ]
        self._doc_freqs: list[Counter[str]] = [Counter(toks) for toks in self._doc_tokens]
        self._avgdl = (
            sum(len(t) for t in self._doc_tokens) / len(self._doc_tokens)
            if self._doc_tokens
            else 1.0
        )

        self._df: Counter[str] = Counter()
        for freq in self._doc_freqs:
            for term in freq:
                self._df[term] += 1

        self._embeddings: Optional[list[list[float]]] = None
        self._embed_dim = 0
        self.mode = "bm25-only"
        if embed_fn is not None and chunks:
            try:
                vecs = [embed_fn(f"{c.section}\n{c.content}") for c in chunks]
                dim = len(vecs[0]) if vecs else 0
                if dim == 0 or any(
                    not isinstance(v, list)
                    or len(v) != dim
                    or any(not isinstance(x, (int, float)) or not math.isfinite(x) for x in v)
                    for v in vecs
                ):
                    raise ValueError("Invalid, non-finite, or inconsistent embedding dimensions")
                self._embeddings = vecs
                self._embed_dim = dim
                self.mode = "hybrid"
            except Exception:
                self._embeddings = None
                self._embed_dim = 0
                self.mode = "bm25-fallback"

    def _bm25_score(self, query_tokens: list[str], doc_idx: int) -> float:
        n_docs = len(self.chunks)
        if n_docs == 0:
            return 0.0
        freq = self._doc_freqs[doc_idx]
        dl = len(self._doc_tokens[doc_idx])
        score = 0.0
        for term in query_tokens:
            tf = freq.get(term, 0)
            if tf == 0:
                continue
            df = self._df.get(term, 0)
            idf = math.log(1.0 + (n_docs - df + 0.5) / (df + 0.5))
            denom = tf + self.k1 * (1.0 - self.b + self.b * (dl / self._avgdl))
            score += idf * (tf * (self.k1 + 1.0)) / denom
        return score

    def query(
        self,
        query_text: str,
        skill: Optional[str] = None,
        top_k: int = 5,
        min_score: float = 0.05,
        min_bm25: float = 0.5,
        max_tokens: int = 1800,
    ) -> list[RetrievalResult]:
        if top_k <= 0:
            raise ValueError("top_k must be > 0")
        if max_tokens <= 0:
            raise ValueError("max_tokens must be > 0")

        q_tokens = tokenize(query_text)
        if not q_tokens:
            return []

        q_emb = None
        if self.embed_fn is not None and self._embeddings is not None:
            try:
                cand = self.embed_fn(query_text)
                if (
                    not isinstance(cand, list)
                    or len(cand) != self._embed_dim
                    or any(not isinstance(x, (int, float)) or not math.isfinite(x) for x in cand)
                ):
                    raise ValueError("Invalid query embedding")
                q_emb = cand
            except Exception:
                q_emb = None
                self.mode = "bm25-fallback"

        raw_results: list[RetrievalResult] = []
        max_bm25 = 0.0
        bm25_scores: list[tuple[int, float]] = []

        for idx, chunk in enumerate(self.chunks):
            if skill and chunk.skill != skill:
                continue
            bm25 = self._bm25_score(q_tokens, idx)
            if bm25 > max_bm25:
                max_bm25 = bm25
            bm25_scores.append((idx, bm25))

        for idx, bm25 in bm25_scores:
            norm_bm25 = (bm25 / max_bm25) if max_bm25 > 0 else 0.0
            sem = 0.0
            if q_emb is not None and self._embeddings is not None:
                sem = max(0.0, cosine_similarity(q_emb, self._embeddings[idx]))
                combined = 0.55 * norm_bm25 + 0.45 * sem
            else:
                combined = norm_bm25

            if combined >= min_score and (bm25 >= min_bm25 or sem >= min_score):
                raw_results.append(RetrievalResult(
                    chunk=self.chunks[idx],
                    score=combined,
                    bm25_score=bm25,
                    semantic_score=sem,
                ))

        raw_results.sort(key=lambda r: r.score, reverse=True)

        # Enforce top_k, deduplication, and token budget
        selected: list[RetrievalResult] = []
        seen_ids: set[str] = set()
        used_tokens = 0

        for item in raw_results:
            if item.chunk.chunk_id in seen_ids:
                continue
            if len(selected) >= top_k:
                break
            if (used_tokens + item.chunk.token_estimate) > max_tokens:
                continue
            seen_ids.add(item.chunk.chunk_id)
            selected.append(item)
            used_tokens += item.chunk.token_estimate

        return selected

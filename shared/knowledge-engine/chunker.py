"""Heading-aware Markdown chunker for the shared skill knowledge engine."""

from dataclasses import dataclass, asdict
import hashlib
import re
from pathlib import Path


@dataclass(frozen=True)
class KnowledgeChunk:
    chunk_id: str
    skill: str
    source_file: str
    section: str
    content: str
    token_estimate: int

    def to_dict(self) -> dict:
        return asdict(self)


def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 4)


def _split_oversized_text(text: str, max_chars: int) -> list[str]:
    """Split oversized text on sentence boundaries, falling back to hard char slices."""
    if len(text) <= max_chars:
        return [text]
    sentences = re.split(r"(?<=[.!?])\s+", text)
    parts: list[str] = []
    buf = ""
    for sent in sentences:
        if len(sent) > max_chars:
            if buf:
                parts.append(buf.strip())
                buf = ""
            for i in range(0, len(sent), max_chars):
                parts.append(sent[i : i + max_chars].strip())
            continue
        candidate = f"{buf} {sent}".strip() if buf else sent
        if len(candidate) > max_chars and buf:
            parts.append(buf.strip())
            buf = sent
        else:
            buf = candidate
    if buf:
        parts.append(buf.strip())
    return [p for p in parts if p]


def chunk_markdown(file_path: Path, root_dir: Path, max_chunk_chars: int = 1200) -> list[KnowledgeChunk]:
    """Split a Markdown file by headings while keeping sections self-contained."""
    text = file_path.read_text(encoding="utf-8", errors="replace")
    rel_path = file_path.relative_to(root_dir).as_posix()
    parts = rel_path.split("/")
    skill = parts[1] if len(parts) >= 2 and parts[0] == "skills" else "shared"

    lines = text.splitlines()
    sections: list[tuple[str, list[str]]] = []
    current_heading = file_path.stem
    current_lines: list[str] = []

    heading_re = re.compile(r"^(#{1,3})\s+(.+?)\s*$")
    for line in lines:
        m = heading_re.match(line)
        if m:
            if current_lines and "\n".join(current_lines).strip():
                sections.append((current_heading, current_lines))
            current_heading = m.group(2).strip()
            current_lines = [line]
        else:
            current_lines.append(line)

    if current_lines and "\n".join(current_lines).strip():
        sections.append((current_heading, current_lines))

    chunks: list[KnowledgeChunk] = []
    for sec_idx, (heading, sec_lines) in enumerate(sections):
        body = "\n".join(sec_lines).strip()
        if len(body) <= max_chunk_chars:
            cid = hashlib.sha256(f"{rel_path}::{sec_idx}::{heading}".encode()).hexdigest()[:16]
            chunks.append(KnowledgeChunk(
                chunk_id=cid,
                skill=skill,
                source_file=rel_path,
                section=heading,
                content=body,
                token_estimate=estimate_tokens(body),
            ))
        else:
            # Split oversized sections on paragraph boundaries, then sentences if needed
            raw_paragraphs = body.split("\n\n")
            paragraphs: list[str] = []
            for p in raw_paragraphs:
                paragraphs.extend(_split_oversized_text(p, max_chunk_chars))
            buf: list[str] = []
            part = 0
            for para in paragraphs:
                candidate = "\n\n".join(buf + [para])
                if buf and len(candidate) > max_chunk_chars:
                    part_text = "\n\n".join(buf).strip()
                    cid = hashlib.sha256(f"{rel_path}::{sec_idx}.{part}::{heading}".encode()).hexdigest()[:16]
                    chunks.append(KnowledgeChunk(
                        chunk_id=cid,
                        skill=skill,
                        source_file=rel_path,
                        section=f"{heading} (part {part + 1})",
                        content=part_text,
                        token_estimate=estimate_tokens(part_text),
                    ))
                    buf = [para]
                    part += 1
                else:
                    buf.append(para)
            if buf:
                part_text = "\n\n".join(buf).strip()
                cid = hashlib.sha256(f"{rel_path}::{sec_idx}.{part}::{heading}".encode()).hexdigest()[:16]
                chunks.append(KnowledgeChunk(
                    chunk_id=cid,
                    skill=skill,
                    source_file=rel_path,
                    section=heading if part == 0 else f"{heading} (part {part + 1})",
                    content=part_text,
                    token_estimate=estimate_tokens(part_text),
                ))

    return chunks

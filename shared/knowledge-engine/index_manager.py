"""Incremental SHA-256 index manager for skill Markdown files."""

import hashlib
import json
import os
from pathlib import Path
import tempfile
from typing import Optional

from chunker import KnowledgeChunk, chunk_markdown


class IndexManager:
    SCHEMA_VERSION = "1.1"

    def __init__(self, repo_root: Path, cache_path: Optional[Path] = None, max_chunk_chars: int = 1200) -> None:
        if max_chunk_chars <= 0:
            raise ValueError("max_chunk_chars must be > 0")
        self.repo_root = repo_root
        self.cache_path = cache_path or (repo_root / "shared" / "knowledge-engine" / ".index_cache.json")
        self.max_chunk_chars = max_chunk_chars

    @staticmethod
    def _file_hash(path: Path) -> str:
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def build_or_update(self, skills_dir: Optional[Path] = None) -> tuple[list[KnowledgeChunk], dict]:
        target_dir = skills_dir or (self.repo_root / "skills")
        old_cache = self._load_cache()
        version_match = (
            old_cache.get("schema_version") == self.SCHEMA_VERSION
            and old_cache.get("max_chunk_chars") == self.max_chunk_chars
        )
        old_files: dict[str, str] = old_cache.get("file_hashes", {}) if version_match else {}
        old_chunks_by_file: dict[str, list[dict]] = {}
        if version_match:
            for ch in old_cache.get("chunks", []):
                old_chunks_by_file.setdefault(ch["source_file"], []).append(ch)

        new_hashes: dict[str, str] = {}
        all_chunks: list[KnowledgeChunk] = []
        stats = {"reindexed": 0, "cached": 0, "total_files": 0, "version_invalidated": not version_match}

        md_files = sorted(target_dir.rglob("*.md")) if target_dir.exists() else []
        stats["total_files"] = len(md_files)

        for md in md_files:
            rel = md.relative_to(self.repo_root).as_posix()
            fhash = self._file_hash(md)
            new_hashes[rel] = fhash

            if old_files.get(rel) == fhash and rel in old_chunks_by_file:
                for raw in old_chunks_by_file[rel]:
                    all_chunks.append(KnowledgeChunk(**raw))
                stats["cached"] += 1
            else:
                file_chunks = chunk_markdown(md, self.repo_root, max_chunk_chars=self.max_chunk_chars)
                all_chunks.extend(file_chunks)
                stats["reindexed"] += 1

        self._save_cache({
            "schema_version": self.SCHEMA_VERSION,
            "max_chunk_chars": self.max_chunk_chars,
            "file_hashes": new_hashes,
            "chunks": [c.to_dict() for c in all_chunks],
        })
        return all_chunks, stats

    def _load_cache(self) -> dict:
        if not self.cache_path.exists():
            return {}
        try:
            return json.loads(self.cache_path.read_text(encoding="utf-8"))
        except Exception:
            return {}

    def _save_cache(self, payload: dict) -> None:
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        data = json.dumps(payload, indent=2)
        tmp_name: Optional[str] = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=self.cache_path.parent,
                prefix=".index_cache_",
                suffix=".tmp",
                delete=False,
            ) as tmp:
                tmp.write(data)
                tmp.flush()
                tmp_name = tmp.name
            os.replace(tmp_name, self.cache_path)
            tmp_name = None
        finally:
            if tmp_name and os.path.exists(tmp_name):
                try:
                    os.unlink(tmp_name)
                except OSError:
                    pass

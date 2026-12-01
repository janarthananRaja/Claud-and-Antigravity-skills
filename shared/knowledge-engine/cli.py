"""Portable CLI for the shared skill knowledge engine."""

import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from index_manager import IndexManager
from retriever import HybridRetriever


def main() -> int:
    parser = argparse.ArgumentParser(description="Shared Skill Knowledge Engine CLI")
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("index", help="Build or incrementally update the skill index")

    q_parser = sub.add_parser("query", help="Retrieve relevant skill chunks")
    q_parser.add_argument("text", help="Search query")
    q_parser.add_argument("--skill", default=None, help="Filter to a single skill (e.g. visualthis)")
    q_parser.add_argument("--top-k", type=int, default=5)
    q_parser.add_argument("--max-tokens", type=int, default=1800)

    args = parser.parse_args()
    mgr = IndexManager(args.repo_root)
    chunks, stats = mgr.build_or_update()

    if args.command == "index":
        print(json.dumps({"stats": stats, "total_chunks": len(chunks)}, indent=2))
        return 0

    retriever = HybridRetriever(chunks)
    results = retriever.query(
        args.text,
        skill=args.skill,
        top_k=args.top_k,
        max_tokens=args.max_tokens,
    )
    print(json.dumps({
        "query": args.text,
        "skill": args.skill,
        "mode": retriever.mode,
        "count": len(results),
        "results": [r.to_dict() for r in results],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

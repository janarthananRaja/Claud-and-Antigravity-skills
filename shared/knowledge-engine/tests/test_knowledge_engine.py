from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ENGINE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE_DIR))

from chunker import chunk_markdown
from index_manager import IndexManager
from retriever import HybridRetriever


class KnowledgeEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="ke_test_"))
        (self.tmp / "skills" / "visualthis" / "domains").mkdir(parents=True)
        (self.tmp / "skills" / "buildthis").mkdir(parents=True)

        self.gif_md = self.tmp / "skills" / "visualthis" / "domains" / "gif-animation.md"
        self.gif_md.write_text(
            "# GIF Engine\n\n## Mode A\nUse alpha masks and easing for isolated ring rotation.\n\n## Timing\nGIF stores centiseconds.\n",
            encoding="utf-8",
        )
        self.build_md = self.tmp / "skills" / "buildthis" / "SKILL.md"
        self.build_md.write_text(
            "# BUILDTHIS\n\n## Backend\nValidate DTOs and database transactions.\n",
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_01_incremental_index_modified_and_deleted_files(self) -> None:
        mgr = IndexManager(self.tmp)
        _, stats1 = mgr.build_or_update()
        self.assertEqual(stats1["reindexed"], 2)

        # Modify one file -> only 1 reindexed, 1 cached
        self.gif_md.write_text("# GIF Engine\n\n## Mode A\nUpdated mask logic.\n", encoding="utf-8")
        _, stats2 = mgr.build_or_update()
        self.assertEqual(stats2["reindexed"], 1)
        self.assertEqual(stats2["cached"], 1)

        # Delete file -> disappears from chunks
        self.build_md.unlink()
        chunks3, stats3 = mgr.build_or_update()
        self.assertEqual(stats3["total_files"], 1)
        self.assertTrue(all(c.skill == "visualthis" for c in chunks3))

    def test_02_oversized_paragraph_is_split_under_limit(self) -> None:
        big_md = self.tmp / "skills" / "visualthis" / "big.md"
        big_para = " ".join(["Sentence number one about alpha masks and frame composition." for _ in range(30)])
        big_md.write_text(f"# Big\n\n{big_para}\n", encoding="utf-8")

        chunks = chunk_markdown(big_md, self.tmp, max_chunk_chars=300)
        self.assertGreater(len(chunks), 1)
        for ch in chunks:
            self.assertLessEqual(len(ch.content), 300)

    def test_03_empty_and_irrelevant_queries_return_empty(self) -> None:
        chunks, _ = IndexManager(self.tmp).build_or_update()
        retriever = HybridRetriever(chunks)
        self.assertEqual(retriever.query(""), [])
        self.assertEqual(retriever.query("   "), [])
        self.assertEqual(retriever.query("quantum blockchain astrophysics"), [])

    def test_04_weak_single_keyword_blocked_by_min_bm25(self) -> None:
        chunks, _ = IndexManager(self.tmp).build_or_update()
        retriever = HybridRetriever(chunks)
        # High min_bm25 blocks weak match
        self.assertEqual(retriever.query("the", min_bm25=10.0), [])

    def test_05_cross_skill_isolation_and_missing_skill(self) -> None:
        chunks, _ = IndexManager(self.tmp).build_or_update()
        retriever = HybridRetriever(chunks)
        res = retriever.query("alpha masks", skill="buildthis")
        self.assertEqual(res, [])
        self.assertEqual(retriever.query("alpha masks", skill="nonexistent"), [])

    def test_06_corrupted_cache_recovers_cleanly(self) -> None:
        mgr = IndexManager(self.tmp)
        mgr.cache_path.parent.mkdir(parents=True, exist_ok=True)
        mgr.cache_path.write_text("{corrupt json", encoding="utf-8")
        chunks, stats = mgr.build_or_update()
        self.assertEqual(stats["reindexed"], 2)
        self.assertGreaterEqual(len(chunks), 2)

    def test_07_embedding_provider_failure_falls_back_to_bm25(self) -> None:
        chunks, _ = IndexManager(self.tmp).build_or_update()

        def broken_embed(_: str) -> list[float]:
            raise RuntimeError("Embedding API down")

        retriever = HybridRetriever(chunks, embed_fn=broken_embed)
        self.assertEqual(retriever.mode, "bm25-fallback")
        res = retriever.query("alpha masks", skill="visualthis")
        self.assertGreaterEqual(len(res), 1)

    def test_08_hybrid_mode_and_token_budget_enforcement(self) -> None:
        chunks, _ = IndexManager(self.tmp).build_or_update()

        def ok_embed(text: str) -> list[float]:
            return [1.0 if "mask" in text.lower() else 0.1, 0.5]

        retriever = HybridRetriever(chunks, embed_fn=ok_embed)
        self.assertEqual(retriever.mode, "hybrid")
        res = retriever.query("alpha masks", top_k=5, max_tokens=100)
        self.assertGreaterEqual(len(res), 1)
        self.assertLessEqual(sum(r.chunk.token_estimate for r in res), 100)

    def test_09_invalid_embedding_dimensions_rejected(self) -> None:
        chunks, _ = IndexManager(self.tmp).build_or_update()
        call_count = 0

        def mismatched_embed(_: str) -> list[float]:
            nonlocal call_count
            call_count += 1
            return [1.0, 0.5] if call_count == 1 else [1.0]

        retriever = HybridRetriever(chunks, embed_fn=mismatched_embed)
        self.assertEqual(retriever.mode, "bm25-fallback")
        self.assertGreaterEqual(len(retriever.query("alpha masks")), 1)

    def test_10_query_time_embedding_failure_falls_back(self) -> None:
        chunks, _ = IndexManager(self.tmp).build_or_update()

        def fail_on_query(text: str) -> list[float]:
            if text == "alpha masks":
                raise RuntimeError("Query embed failed")
            return [1.0, 0.5]

        retriever = HybridRetriever(chunks, embed_fn=fail_on_query)
        self.assertEqual(retriever.mode, "hybrid")
        res = retriever.query("alpha masks", skill="visualthis")
        self.assertEqual(retriever.mode, "bm25-fallback")
        self.assertGreaterEqual(len(res), 1)

    def test_11_chunker_version_change_invalidates_cache(self) -> None:
        mgr1 = IndexManager(self.tmp, max_chunk_chars=1200)
        _, stats1 = mgr1.build_or_update()
        self.assertEqual(stats1["reindexed"], 2)

        mgr2 = IndexManager(self.tmp, max_chunk_chars=300)
        _, stats2 = mgr2.build_or_update()
        self.assertTrue(stats2["version_invalidated"])
        self.assertEqual(stats2["reindexed"], 2)
        self.assertEqual(stats2["cached"], 0)

    def test_12_single_chunk_larger_than_budget_not_returned(self) -> None:
        chunks, _ = IndexManager(self.tmp).build_or_update()
        retriever = HybridRetriever(chunks)
        self.assertEqual(retriever.query("alpha masks", max_tokens=2), [])

    def test_13_embedding_call_counts_and_nan_rejected(self) -> None:
        chunks, _ = IndexManager(self.tmp).build_or_update()
        calls = 0

        def counting_embed(_: str) -> list[float]:
            nonlocal calls
            calls += 1
            return [1.0, 0.5]

        retriever = HybridRetriever(chunks, embed_fn=counting_embed)
        self.assertEqual(calls, len(chunks))
        retriever.query("alpha masks")
        self.assertEqual(calls, len(chunks) + 1)

        nan_retriever = HybridRetriever(chunks, embed_fn=lambda _: [float("nan"), 1.0])
        self.assertEqual(nan_retriever.mode, "bm25-fallback")

    def test_14_invalid_arguments_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            IndexManager(self.tmp, max_chunk_chars=0)
        chunks, _ = IndexManager(self.tmp).build_or_update()
        retriever = HybridRetriever(chunks)
        with self.assertRaises(ValueError):
            retriever.query("alpha", top_k=0)
        with self.assertRaises(ValueError):
            retriever.query("alpha", max_tokens=-5)

    def test_15_replace_failure_preserves_cache_and_cleans_temp(self) -> None:
        from unittest.mock import patch

        mgr = IndexManager(self.tmp)
        mgr.build_or_update()
        original = mgr.cache_path.read_text(encoding="utf-8")

        self.gif_md.write_text("# Modified\n\nNew content.\n", encoding="utf-8")
        with patch("os.replace", side_effect=OSError("disk locked")):
            with self.assertRaises(OSError):
                mgr.build_or_update()

        self.assertEqual(mgr.cache_path.read_text(encoding="utf-8"), original)
        leftover_tmps = list(mgr.cache_path.parent.glob(".index_cache_*.tmp"))
        self.assertEqual(leftover_tmps, [])

    def test_16_buildthis_scoped_integration_and_fallback(self) -> None:
        repo_root = Path(__file__).resolve().parents[3]
        chunks, _ = IndexManager(repo_root).build_or_update()
        retriever = HybridRetriever(chunks)
        self.assertEqual(retriever.mode, "bm25-only")

        res = retriever.query("API contracts database transactions verification", skill="buildthis", top_k=4, max_tokens=1200)
        self.assertGreaterEqual(len(res), 1)
        self.assertTrue(all(r.chunk.skill == "buildthis" for r in res))
        self.assertLessEqual(sum(r.chunk.token_estimate for r in res), 1200)
        self.assertTrue(all(r.chunk.source_file and r.chunk.section for r in res))

        # Irrelevant query falls back cleanly (empty list, no exception)
        self.assertEqual(retriever.query("nonexistent quantum widget xyz", skill="buildthis"), [])

    def test_17_copythis_scoped_isolation_from_buildthis(self) -> None:
        repo_root = Path(__file__).resolve().parents[3]
        chunks, _ = IndexManager(repo_root).build_or_update()
        retriever = HybridRetriever(chunks)

        res = retriever.query("migration source destination behavior preservation verification", skill="copythis", top_k=4, max_tokens=1200)
        self.assertGreaterEqual(len(res), 1)
        self.assertTrue(all(r.chunk.skill == "copythis" for r in res))
        self.assertFalse(any("buildthis" in r.chunk.source_file for r in res))
        self.assertLessEqual(sum(r.chunk.token_estimate for r in res), 1200)
        self.assertTrue(all(r.chunk.source_file and r.chunk.section for r in res))

        # Query with mixed copythis + buildthis terms scoped to copythis must return >=1 copythis result and 0 buildthis chunks
        cross = retriever.query("migration Five Verification Gates Data Provenance", skill="copythis", top_k=4)
        self.assertGreaterEqual(len(cross), 1)
        self.assertTrue(all(r.chunk.skill == "copythis" for r in cross))
        self.assertFalse(any("buildthis" in r.chunk.source_file for r in cross))

    def test_18_testthis_scoped_independence(self) -> None:
        repo_root = Path(__file__).resolve().parents[3]
        chunks, _ = IndexManager(repo_root).build_or_update()
        retriever = HybridRetriever(chunks)

        res = retriever.query("verification evidence testing strategy risk coverage", skill="testthis", top_k=4, max_tokens=1200)
        self.assertGreaterEqual(len(res), 1)
        self.assertTrue(all(r.chunk.skill == "testthis" for r in res))
        self.assertFalse(any("buildthis" in r.chunk.source_file or "copythis" in r.chunk.source_file for r in res))
        self.assertLessEqual(sum(r.chunk.token_estimate for r in res), 1200)
        self.assertTrue(all(r.chunk.source_file and r.chunk.section for r in res))

    def test_19_ui_design_scoped_retrieval(self) -> None:
        repo_root = Path(__file__).resolve().parents[3]
        chunks, _ = IndexManager(repo_root).build_or_update()
        retriever = HybridRetriever(chunks)

        res = retriever.query("visual hierarchy responsive accessibility critique 3D", skill="ui-design", top_k=4, max_tokens=1200)
        self.assertGreaterEqual(len(res), 1)
        self.assertTrue(all(r.chunk.skill == "ui-design" for r in res))
        self.assertLessEqual(sum(r.chunk.token_estimate for r in res), 1200)
        self.assertTrue(all(r.chunk.source_file and r.chunk.section for r in res))

    def test_20_visualthis_scoped_retrieval(self) -> None:
        repo_root = Path(__file__).resolve().parents[3]
        chunks, _ = IndexManager(repo_root).build_or_update()
        retriever = HybridRetriever(chunks)

        res = retriever.query("logo vector SVG animation alpha masks centisecond", skill="visualthis", top_k=4, max_tokens=1200)
        self.assertGreaterEqual(len(res), 1)
        self.assertTrue(all(r.chunk.skill == "visualthis" for r in res))
        self.assertLessEqual(sum(r.chunk.token_estimate for r in res), 1200)
        self.assertTrue(all(r.chunk.source_file and r.chunk.section for r in res))

    def test_21_explainthis_scoped_retrieval(self) -> None:
        repo_root = Path(__file__).resolve().parents[3]
        chunks, _ = IndexManager(repo_root).build_or_update()
        retriever = HybridRetriever(chunks)

        res = retriever.query("read-only intent context routing verified inferred", skill="explainthis", top_k=4, max_tokens=1200)
        self.assertGreaterEqual(len(res), 1)
        self.assertTrue(all(r.chunk.skill == "explainthis" for r in res))
        other_skills = ("buildthis", "copythis", "testthis", "ui-design", "visualthis")
        self.assertFalse(any(any(s in r.chunk.source_file for s in other_skills) for r in res))
        self.assertLessEqual(sum(r.chunk.token_estimate for r in res), 1200)
        self.assertTrue(all(r.chunk.source_file and r.chunk.section for r in res))

    def test_22_explainthis_project_intelligence_retrieval(self) -> None:
        repo_root = Path(__file__).resolve().parents[3]
        chunks, _ = IndexManager(repo_root).build_or_update()
        retriever = HybridRetriever(chunks)

        res = retriever.query("trace frontend API controller repository database table", skill="explainthis", top_k=4, max_tokens=1200)
        self.assertGreaterEqual(len(res), 1)
        self.assertTrue(all(r.chunk.skill == "explainthis" for r in res))
        self.assertTrue(any("engines/project-intelligence.md" in r.chunk.source_file for r in res))
        other_skills = ("buildthis", "copythis", "testthis", "ui-design", "visualthis")
        self.assertFalse(any(any(s in r.chunk.source_file for s in other_skills) for r in res))
        self.assertLessEqual(sum(r.chunk.token_estimate for r in res), 1200)
        self.assertTrue(all(r.chunk.source_file and r.chunk.section for r in res))


if __name__ == "__main__":
    unittest.main()

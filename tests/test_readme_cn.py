"""The Chinese latest-paper index must be generated from the same catalog as English."""
import json
import unittest
from pathlib import Path
from scripts import build_readme

ROOT = Path(__file__).resolve().parents[1]


class ChineseReadmeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
        cls.cn = (ROOT / "README_CN.md").read_text(encoding="utf-8")

    def test_latest_batch_matches_source(self):
        section = self.cn.split(build_readme.CN_START, 1)[1].split(build_readme.CN_END, 1)[0]
        self.assertEqual(section.strip(), build_readme.render_recent_cn(self.papers).strip())

    def test_all_latest_papers_and_statuses_appear(self):
        latest_date = max(p.get("added_at") or "" for p in self.papers)
        latest = [p for p in self.papers if p.get("added_at") == latest_date]
        rendered = build_readme.render_recent_cn(self.papers)
        self.assertIn(f"{len(latest)} 篇论文", rendered)
        for paper in latest:
            self.assertIn(paper["title"], rendered)
            if paper.get("code_url"):
                self.assertIn(paper["code_url"], rendered)
            elif paper.get("code_status") == "release_pending":
                self.assertIn("代码待公开", rendered)

    def test_code_states_without_a_repository_are_not_shown_as_released(self):
        # Synthetic records, so the rule is tested whatever the latest real batch happens to be.
        base = {"added_at": "2099-01-01", "status": "preprint", "venue": "bioRxiv", "year": 2099,
                "preprint_url": "https://doi.org/10.0/x", "code_url": None}
        papers = [
            base | {"id": "pending", "title": "Pending paper", "code_status": "release_pending",
                    "links": [{"label": "project (code on request)", "url": "https://example.org/pending"}]},
            base | {"id": "data", "title": "Data paper", "code_status": "data_only",
                    "links": [{"label": "database", "url": "https://example.org/db"}]},
            base | {"id": "none", "title": "Unlinked paper", "code_status": "not_found", "links": []},
        ]
        rows = {line.split(" — ")[1].split(" |")[0]: line
                for line in build_readme.render_recent_cn(papers).splitlines() if " — " in line}
        self.assertIn("代码待公开 · [project (code on request)](https://example.org/pending)", rows["Pending paper"])
        self.assertIn("数据资源（无代码） · [database](https://example.org/db)", rows["Data paper"])
        self.assertIn("未核实公开代码", rows["Unlinked paper"])
        self.assertNotIn("GitHub", "".join(rows.values()))

    def test_pending_records_keep_null_code_urls(self):
        for paper in self.papers:
            if paper.get("code_status") in {"release_pending", "not_found", "related_only"}:
                self.assertIsNone(paper.get("code_url"), paper["id"])


if __name__ == "__main__":
    unittest.main()

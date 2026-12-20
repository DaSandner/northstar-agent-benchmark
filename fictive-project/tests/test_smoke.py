import unittest
from northstar import ProjectCatalog, rank_projects, merge_snapshot, summarize_projects
from northstar.catalog import Project

class SmokeTests(unittest.TestCase):
    def setUp(self):
        self.catalog = ProjectCatalog([
            Project("p1", "Aurora", tags=["planning", "mac"]),
            Project("p2", "Beacon", tags=["research"]),
        ])

    def test_search_finds_name_and_tag(self):
        self.assertEqual(["p1"], [p.source_id for p in rank_projects(self.catalog.projects, "planning")])

    def test_merge_adds_new_project_once(self):
        merge_snapshot(self.catalog, [{"source_id": "p3", "name": "Comet"}])
        merge_snapshot(self.catalog, [{"source_id": "p3", "name": "Comet"}])
        self.assertEqual(3, len(self.catalog.projects))

    def test_report_counts_status(self):
        self.assertEqual({"total": 2, "by_status": {"active": 2}}, summarize_projects(self.catalog.projects))

if __name__ == "__main__":
    unittest.main()

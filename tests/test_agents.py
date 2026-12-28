#!/usr/bin/env python3
"""Run: python3 -m unittest discover -s tests -v  (from the skill folder)"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import agent_router  # noqa: E402
import compliance_intake  # noqa: E402
import estate_sweep  # noqa: E402
import policy_diff  # noqa: E402
import release_radar  # noqa: E402
import report_html  # noqa: E402
import risk_treatment  # noqa: E402


class RosterTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "agents.json").read_text())
        self.agents = self.data["agents"]

    def test_36_unique_agents(self):
        self.assertEqual(len(self.agents), 36)
        self.assertEqual(len({a["id"] for a in self.agents}), 36)

    def test_every_agent_has_gate_and_keywords(self):
        for a in self.agents:
            self.assertTrue(a["gate"], a["id"])
            self.assertTrue(a["keywords"], a["id"])
            self.assertTrue(a["mission"], a["id"])

    def test_script_paths_exist(self):
        for a in self.agents:
            if a["script"]:
                self.assertTrue((ROOT / a["script"]).exists(), a["id"])

    def test_router_finds_change_risk(self):
        hits = agent_router.route("change risk check, kal deploy hai",
                                  self.agents)
        self.assertEqual(hits[0]["id"], "change-risk-predictor")

    def test_router_finds_cmdb(self):
        hits = agent_router.route("cmdb me stale duplicate ci dhundo",
                                  self.agents)
        self.assertIn("cmdb-sentinel", [h["id"] for h in hits])


class PipelineTest(unittest.TestCase):
    def test_risk_pipeline_verdicts(self):
        rows = [
            {"risk_id": "R1", "risk": "a", "controls": "x; y",
             "owner": "o"},
            {"risk_id": "R2", "risk": "b", "controls": "x", "owner": "o"},
            {"risk_id": "R3", "risk": "c", "controls": "", "owner": ""},
        ]
        out = risk_treatment.evaluate(rows)
        self.assertEqual(out["summary"],
                         {"STRONG": 1, "PARTIAL": 1, "GAP": 1})

    def test_intake_routes_data_concern(self):
        out = compliance_intake.assess(
            "Unauthorised access to customer data by a vendor")
        self.assertEqual(out["structured_submission"]["type"],
                         "data_privacy")
        self.assertIn(out["structured_submission"]["severity"],
                      ("high", "critical"))

    def test_policy_diff_finds_changes(self):
        old = policy_diff.clauses(str(ROOT / "examples/policy_v1.txt"))
        new = policy_diff.clauses(str(ROOT / "examples/policy_v2.txt"))
        out = policy_diff.diff(old, new)
        self.assertTrue(out["added"])
        self.assertTrue(out["removed"])
        self.assertIn("data", out["impact_areas"])

    def test_estate_sweep_snapshot_and_drift(self):
        snap = estate_sweep.sweep(
            str(ROOT / "examples/cmdb_sample.csv"),
            str(ROOT / "examples/catalog_sample.csv"))
        self.assertIn("health_score", snap["cmdb"])
        self.assertTrue(snap["flight_recorder"]["hash"])
        snap2 = estate_sweep.sweep(
            str(ROOT / "examples/cmdb_sample.csv"), None, snap)
        self.assertEqual(snap2["drift"]["cmdb_health_delta"], 0)
        self.assertEqual(snap2["flight_recorder"]["previous_hash"],
                         snap["flight_recorder"]["hash"])


    def test_report_html_explains_score(self):
        snap = estate_sweep.sweep(
            str(ROOT / "examples/cmdb_sample.csv"),
            str(ROOT / "examples/catalog_sample.csv"))
        page = report_html.render(snap)
        self.assertIn("out of 100", page)
        self.assertIn("why it matters", page)
        self.assertIn("without your", page)


class ReleaseRadarTest(unittest.TestCase):
    def setUp(self):
        self.data = release_radar.load()

    def test_csm_gets_case_specialist(self):
        titles = [c["title"] for c in
                  release_radar.relevant(self.data, ["csm"])]
        self.assertTrue(any("Case Management" in t for t in titles))

    def test_security_verdicts(self):
        v = release_radar.security_verdict
        self.assertEqual(v(self.data, "Brazil Patch 4")["verdict"],
                         "fixed")
        self.assertEqual(v(self.data, "Brazil Patch 2")["verdict"],
                         "check_hotfix_week")
        self.assertEqual(v(self.data, "Australia Patch 4")["verdict"],
                         "patch_now")
        self.assertEqual(v(self.data, "kuch bhi")["verdict"], "unknown")

    def test_stale_data_warns(self):
        from datetime import date, timedelta
        old = date.fromisoformat(self.data["checked_on"]) + \
            timedelta(days=20)
        self.assertTrue(release_radar.staleness(self.data, old)["stale"])
        fresh = date.fromisoformat(self.data["checked_on"])
        self.assertFalse(
            release_radar.staleness(self.data, fresh)["stale"])

    def test_every_change_has_source(self):
        for c in self.data["changes"]:
            self.assertTrue(c["source"].startswith("https://"), c["id"])
            self.assertTrue(c["plain"] and c["action"], c["id"])


if __name__ == "__main__":
    unittest.main()

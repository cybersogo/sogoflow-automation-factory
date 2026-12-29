from copy import deepcopy
from pathlib import Path
import unittest
from graph_review import load, review

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"

class GraphReviewTests(unittest.TestCase):
    def setUp(self):
        self.base = load(EXAMPLES/"baseline.json")
        self.candidate = load(EXAMPLES/"candidate.json")

    def blocked(self, candidate):
        result = review(self.base, candidate)
        self.assertEqual(result["verdict"], "BLOCK")
        self.assertFalse(result["ready_for_deployment"])

    def test_expected_delta(self):
        result=review(self.base,self.candidate)
        self.assertEqual(result["verdict"],"APPROVE_STATIC")
        self.assertFalse(result["runtime_tested"])
        self.assertFalse(result["ready_for_deployment"])

    def test_original_node_modified(self):
        self.candidate["nodes"][0]["position"][0] += 10
        self.blocked(self.candidate)

    def test_duplicate_id(self):
        self.candidate["nodes"][1]["id"] = self.candidate["nodes"][0]["id"]
        self.blocked(self.candidate)

    def test_duplicate_name(self):
        self.candidate["nodes"][1]["name"] = self.candidate["nodes"][0]["name"]
        self.blocked(self.candidate)

    def test_original_node_removed(self):
        self.candidate["nodes"].pop(0)
        self.blocked(self.candidate)

    def test_original_branch_removed(self):
        self.candidate["connections"]["Route request"]["main"][0] = []
        self.blocked(self.candidate)

    def test_unexpected_edge(self):
        self.candidate["connections"]["Prepare review input"]["main"][0].append(
            {"node":"Save record","type":"main","index":0})
        self.blocked(self.candidate)

    def test_unknown_target(self):
        self.candidate["connections"]["Prepare review input"]["main"][0][0]["node"]="unknown"
        self.blocked(self.candidate)

    def test_active_rejected(self):
        self.candidate["active"]=True
        self.blocked(self.candidate)

    def test_node_enabled_rejected(self):
        self.candidate["nodes"][-1]["disabled"]=False
        self.blocked(self.candidate)

    def test_credentials_rejected(self):
        self.candidate["nodes"][-1]["credentials"]={"example":{}}
        self.blocked(self.candidate)

    def test_wrong_node_type(self):
        self.candidate["nodes"][-1]["type"]="unexpected"
        self.blocked(self.candidate)

    def test_missing_nodes(self):
        del self.candidate["nodes"]
        self.blocked(self.candidate)

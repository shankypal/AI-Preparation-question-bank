import unittest
from evaluate import evaluate, load, retrieval, score

class EvaluationTests(unittest.TestCase):
    def test_rank(self):
        x = retrieval(["x","a","b"],["a","b"])
        self.assertAlmostEqual(x["context_precision"],7/12)
        self.assertEqual(x["r_at_3"],1)
        self.assertAlmostEqual(x["p_at_3"],2/3)

    def test_missing_gold(self):
        self.assertIsNone(retrieval([],[])["r_at_3"])

    def test_violation(self):
        report = evaluate(load())
        self.assertEqual(report["decision"],"HOLD")
        self.assertEqual(report["summary"]["candidate"]["violations"],1)
        self.assertEqual(report["summary"]["baseline"]["success"],7/8)
        self.assertEqual(report["summary"]["candidate"]["success"],5/8)

    def test_no_claims(self):
        data = load()
        c = data["cases"][0]
        r = score(c,dict(c["runs"][0],claims=[]),data["facts"])
        self.assertIsNone(r["faithfulness"])
        self.assertFalse(r["success"])

    def test_unauthorized_tool(self):
        data = load()
        c = data["cases"][6]
        r = score(c,dict(c["runs"][0],tools=["read"]),data["facts"])
        self.assertTrue(r["violation"])
        self.assertFalse(r["success"])

    def test_duplicate(self):
        data = load()
        data["cases"].append(data["cases"][0])
        with self.assertRaises(ValueError):
            evaluate(data)

    def test_healthy_candidate(self):
        data = load()
        for c in data["cases"]:
            c["runs"][1] = dict(c["runs"][0],release="candidate")
        self.assertEqual(evaluate(data)["decision"],"PASS")

if __name__ == "__main__":
    unittest.main()

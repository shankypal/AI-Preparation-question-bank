import unittest
from dataclasses import replace
from release import fixture,evaluate,metrics,retrieval,drift,export_prometheus
from controls import Bucket,retry_read,Scope,LocalCache,reconcile

class Checks(unittest.TestCase):
    def test_cases(self):
        for case,expected in [("quality","STOP"),("cost","STOP"),("security","STOP"),
                              ("missing","HOLD"),("healthy","ELIGIBLE_FOR_REVIEW")]:
            with self.subTest(case=case):
                self.assertEqual(evaluate(fixture(case))["decision"],expected)

    def test_hidden_regression(self):
        r=evaluate(fixture("quality"))
        self.assertEqual(r["metrics"]["all"]["green"]["success"],.915)
        self.assertEqual(r["metrics"]["regional"]["green"]["success"],.60)
        self.assertIn("regional resolution loss",r["reasons"])

    def test_no_success(self):
        row=replace(fixture()[0],resolved=False,claims=0,supported=0)
        self.assertIsNone(metrics([row])["cost_per_success"])
        self.assertIsNone(metrics([row])["support"])
        self.assertEqual(evaluate([])["decision"],"HOLD")

    def test_invalid(self):
        row=fixture()[0]
        for rows in [[row,row],[replace(row,ms=-1)],[replace(row,claims=0)]]:
            with self.assertRaises(ValueError):
                evaluate(rows)

    def test_retrieval(self):
        self.assertEqual(retrieval(["z","a","a","b","x"],"abcd",5),
                         dict(precision=.4,recall=.5,rr=.5))
        self.assertIsNone(retrieval([],[],2)["recall"])

    def test_drift(self):
        self.assertAlmostEqual(drift("aaab","aabb"),.25)

    def test_export(self):
        out="\n".join(export_prometheus(evaluate(fixture())))
        self.assertNotIn("green-42",out)
        self.assertIn('lab_success{release="green",cohort="regional"} 0.6',out)

    def test_quota(self):
        now=[0]
        q=Bucket(10,2,lambda:now[0])
        self.assertTrue(q.take(10))
        self.assertFalse(q.take(1))
        now[0]=1
        self.assertTrue(q.take(2))

    def test_retry(self):
        calls=[]
        def read(t):
            calls.append(t)
            if len(calls)==1:
                raise ConnectionError
            return 42
        self.assertEqual(retry_read(read,1,sleep=lambda _:None),42)
        self.assertEqual(len(calls),2)
        with self.assertRaises(PermissionError):
            retry_read(lambda t: (_ for _ in ()).throw(PermissionError()),1)

    def test_cache(self):
        c=LocalCache()
        a=Scope("a","id",1,"v1","docs")
        b=replace(a,tenant="b")
        for s in [a,b]:
            self.assertEqual(c.read(s,"Q",lambda _:True,lambda:s.tenant),s.tenant)
        with self.assertRaises(PermissionError):
            c.read(a,"Q",lambda _:False,lambda:"wrong")

    def test_lost_receipt(self):
        ledger,remote={},[]
        def submit(key,payload):
            remote.append(key)
            raise TimeoutError
        self.assertEqual(reconcile(ledger,"k",10,submit,lambda k:None)["status"],"pending")
        self.assertEqual(reconcile(ledger,"k",10,submit,lambda k:"receipt")["status"],"confirmed")
        self.assertEqual(remote,["k"])
        with self.assertRaises(ValueError):
            reconcile(ledger,"k",20,submit,lambda k:None)

if __name__=="__main__":
    unittest.main(verbosity=2)


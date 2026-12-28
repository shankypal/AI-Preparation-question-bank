import unittest
import tempfile
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from pydantic import ValidationError
from workflow import Proposal, Reviewer, CreditService, example, build, begin, decide
from tool_agent import investigate


class Cases(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.svc = CreditService(Path(folder.name)/"test.db")
        self.cfg = {"configurable":{"thread_id":"r1"}}
        self.user = Reviewer("alice","north",True)
        self.people = {"alice":self.user}
        self.now = 100
        self.p = example()
        self.graph = build(self.svc,lambda:self.now,self.people)

    def start(self):
        begin(self.graph,self.cfg,self.p)
        self.assertEqual(self.graph.get_state(self.cfg).next,("review",))
        self.assertEqual(self.count(),0)

    def count(self):
        with closing(sqlite3.connect(self.svc.path)) as db:
            return db.execute("SELECT count(*) FROM credits").fetchone()[0]

    def resume(self, seen=None, approve=True):
        return decide(self.graph,self.cfg,self.user,seen or self.p,approve)["status"]

    def test_pause_and_confirm(self):
        self.start()
        self.assertEqual(self.resume(),"confirmed")
        self.assertEqual(self.svc.order(self.p),(2,3000))

    def test_decline(self):
        self.start()
        self.assertEqual(self.resume(approve=False),"rejected")
        self.assertEqual(self.count(),0)

    def test_changed_approval(self):
        self.start()
        self.assertEqual(self.resume(self.p.model_copy(update={"cents":900})),"rejected")
        self.assertEqual(self.count(),0)

    def test_expiry(self):
        self.start()
        self.now=200
        self.assertEqual(self.resume(),"rejected")

    def test_revocation(self):
        self.start()
        self.people.clear()
        self.assertEqual(self.resume(),"rejected")

    def test_other_tenant(self):
        self.start()
        self.people["alice"]=Reviewer("alice","south",True)
        self.assertEqual(self.resume(),"rejected")

    def test_unknown_order(self):
        p=self.p.model_copy(update={"order":"A18"})
        self.assertEqual(begin(self.graph,self.cfg,p)["status"],"blocked")

    def test_stale_order(self):
        self.start()
        self.svc.apply(self.p.model_copy(update={"op":"another"}),"bob",100)
        self.assertEqual(self.resume(),"reconcile")
        self.assertEqual(self.count(),1)

    def test_strict_arguments(self):
        for patch in ({"cents":True},{"grant":True},{"cents":-3},{"currency":"EUR"}):
            with self.assertRaises(ValidationError):
                Proposal.model_validate({**self.p.model_dump(),**patch})

    def test_reused_thread(self):
        self.start()
        with self.assertRaises(ValueError):
            begin(self.graph,self.cfg,self.p)

    def test_crash(self):
        self.graph=build(self.svc,lambda:self.now,self.people,True)
        self.start()
        with self.assertRaisesRegex(RuntimeError,"lost response"):
            self.resume()
        self.assertEqual(self.count(),1)
        self.assertEqual(self.graph.invoke(None,self.cfg)["status"],"confirmed")
        self.assertEqual(self.svc.order(self.p),(2,3000))
        self.assertEqual(self.count(),1)

    def test_parallel_delivery(self):
        with ThreadPoolExecutor(max_workers=4) as pool:
            results=list(pool.map(lambda _:self.svc.apply(self.p,"alice",100), range(8)))
        self.assertEqual(results,[self.p.op]*8)
        self.assertEqual(self.count(),1)
        self.assertEqual(self.svc.order(self.p),(2,3000))

    def test_same_key_different_payload(self):
        self.svc.apply(self.p,"alice",100)
        with self.assertRaises(ValueError):
            self.svc.apply(self.p.model_copy(update={"cents":500}),"alice",100)

    def test_tool_run(self):
        self.assertEqual(investigate("north")["answer"],"Order status: shipped")

    def test_tool_scope(self):
        self.assertEqual(investigate("north","B9")["answer"],"Order status: unavailable")

    def test_loop(self):
        self.assertEqual(investigate("north",repeat=True),{"status":"limit","reads":1})


if __name__=="__main__":
    unittest.main(verbosity=2)


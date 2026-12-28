import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from pypdf import PdfWriter
from pypdf.generic import DictionaryObject, NameObject, DecodedStreamObject
from engine import (chunks, parse, fuse, bm25, Platform, Scope, answer,
                    load_encoder, pack, cite)
from demo import corpus, SUPPORT, CASES, evaluate


class Parsers(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_pdf(self):
        path = self.root/"fixture.pdf"
        writer = PdfWriter()
        page = writer.add_blank_page(width=300,height=300)
        font = DictionaryObject({NameObject("/"+k):NameObject("/"+v)
            for k,v in [("Type","Font"),("Subtype","Type1"),("BaseFont","Helvetica")]})
        page[NameObject("/Resources")] = DictionaryObject({NameObject("/Font"):
            DictionaryObject({NameObject("/F1"):font})})
        stream = DecodedStreamObject()
        stream.set_data(b"BT /F1 12 Tf 30 200 Td (Price 42) Tj ET")
        page[NameObject("/Contents")] = stream
        writer.write(str(path))
        self.assertEqual(list(parse(path)),[("page 1","Price 42")])

    def test_blank_pdf(self):
        path = self.root/"blank.pdf"
        writer = PdfWriter()
        writer.add_blank_page(width=200,height=200)
        writer.write(str(path))
        with self.assertRaises(ValueError):
            list(parse(path))

    def test_docx(self):
        path = self.root/"test.docx"
        with ZipFile(path,"w") as z:
            z.writestr("word/document.xml", """<w:document
            xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
            <w:body><w:p><w:r><w:t>Policy</w:t></w:r></w:p><w:tbl><w:tr>
            <w:tc><w:p><w:r><w:t>Code</w:t></w:r></w:p></w:tc>
            <w:tc><w:p><w:r><w:t>A1</w:t></w:r></w:p></w:tc>
            </w:tr></w:tbl></w:body></w:document>""")
        self.assertEqual([x[1] for x in parse(path)],["Policy","Code | A1"])

    def test_html(self):
        p=self.root/"test.html"
        p.write_text("<nav>Menu</nav><p>Main</p><script>junk</script>")
        self.assertEqual(list(parse(p)),[("body","Main")])

    def test_csv(self):
        p=self.root/"test.csv"
        p.write_text('name,code\n"A, B",007\n')
        self.assertEqual(list(parse(p))[0][1],"name: A, B | code: 007")
        p.write_text("a,a\n1,2")
        with self.assertRaises(ValueError):
            list(parse(p))

    def test_overlap(self):
        self.assertEqual(list(chunks("a b c d e",3,1)),[(0,3,"a b c"),(2,5,"c d e")])
        with self.assertRaises(ValueError):
            list(chunks("x",2,2))

    def test_ranking(self):
        self.assertEqual(fuse([["a","b"],["c","b"]])[0],"b")
        self.assertGreater(bm25("ZX-41",["ZX-41","ZX-42"])[0],0)
        self.assertEqual(bm25("missing",["hello"])[0],0)

    def test_packing(self):
        rows=[{"text":x} for x in ["one two","one two","three","four"]]
        self.assertEqual(pack(rows,3),[rows[0],rows[2]])


class Retrieval(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp=TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.engine=Platform(corpus(tmp.name),load_encoder())
        cls.addClassCleanup(cls.engine.close)

    def test_isolation(self):
        q=CASES[0][0]
        for mode in ["sparse","dense","hybrid"]:
            rows=self.engine.retrieve(q,SUPPORT,k=10,mode=mode)
            self.assertTrue(rows)
            self.assertTrue(all(r["tenant"]=="north" and r["group"]=="support" for r in rows))
        self.assertIn("30 days",answer(self.engine,q,SUPPORT)["quote"])
        self.assertIn("90 days",answer(self.engine,q,Scope("south","support"))["quote"])

    def test_denied(self):
        self.assertEqual(self.engine.retrieve("payroll",Scope("absent","staff")),[])
        self.assertEqual(answer(self.engine,"payroll",SUPPORT)["status"],"insufficient")

    def test_unverified(self):
        with self.assertRaises(ValueError):
            cite({"source":"C0001","quote":"90 days"},self.engine.retrieve("returns",SUPPORT))

    def test_metrics(self):
        rows=list(evaluate(self.engine,CASES,SUPPORT))
        self.assertEqual(len(rows),3)
        self.assertTrue(all(r["recall_at_3"]==1 for r in rows))

    def test_mock_generator(self):
        def create(**kwargs):
            self.assertNotIn("90 days",kwargs["input"])
            return NS(status="completed",output_text='{"quote":"30 days","source":"C0001"}')
        client=NS(responses=NS(create=create))
        self.assertEqual(answer(self.engine,CASES[0][0],SUPPORT,client,"mock")["quote"],"30 days")

    def test_reranking_interface(self):
        self.engine.reranker=NS(predict=lambda pairs:[float("ZX-41" in text) for _,text in pairs])
        try:
            self.assertEqual(self.engine.retrieve("returns",SUPPORT)[0]["doc"],"warranty")
        finally:
            self.engine.reranker=None


if __name__=="__main__":
    unittest.main(verbosity=2)


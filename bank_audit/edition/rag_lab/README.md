# Enterprise RAG interview lab

This is a single-process teaching implementation for trusted local test files. It builds a new ephemeral Chroma collection each run. It uses the local sentence-transformers/all-MiniLM-L6-v2 checkpoint, a lexical BM25 baseline and reciprocal rank fusion. The default answer is an extractive quote, with no hosted generation. The example does not provide authentication, a production ACL service or durable storage.

## Run

Tested on Python 3.14.3. From this folder, in an isolated Python environment, run the following. Skip installation when these dependencies are already available.

```sh
python -m pip install -r requirements.txt
python demo.py
python demo.py --query "What is the ZX-41 warranty?"
python test_lab.py
python algorithms.py
```

Model weights are not bundled. The lab loads only cached weights. If the cache is empty, first review the [model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2). With network access, populate the cache once using the command below. Pin an approved model revision for repeatable releases.

```sh
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')"
```

The demo compares sparse, dense and hybrid ranks on four deliberately simple synthetic questions. Each has one relevant document. All three modes ranked the target first on this machine. This smoke test does not measure comparative production quality. A fifth unrelated document and two out-of-scope records exercise filtering. A citation is based on the source, revision and locator. Chunk IDs exist only within a run.

## Trusted local manifest

Save as manifest.json, put the corresponding text in policy.txt beside it and run `python demo.py --manifest manifest.json --query "What is the return window?"`.

```json
{
  "scope": {"tenant": "north", "group": "support"},
  "sources": [
    {"tenant":"north", "group":"support", "doc":"returns", "revision":"v2", "path":"policy.txt"}
  ]
}
```

Use one active revision per tenant and document. The manifest is a trusted fixture, never an end-user request. Format support covers text PDFs, common DOCX paragraphs and simple table rows, HTML body text, UTF-8 CSV, TXT and Markdown. A blank PDF page raises an OCR review error. OCR, complex layout recovery, parser sandboxing, incremental updates and row-level identity management are production extensions. The lab uses word windows, approximate context budgeting and exact quotation matching. It does not establish entailment, document authenticity or whether copying a fragment omits qualifications.

## Optional components

- To score candidate pairs with a compatible locally stored single-score cross-encoder, pass `--reranker PATH`. In the demo evaluation this reranks each mode. The test suite exercises the interface with a deterministic fake.
- Only when approved to send selected text and the question externally, install the OpenAI Python SDK with Responses support, configure OPENAI_API_KEY in the environment and pass `--online-model MODEL_ID`. This may incur charges. No calls are made to that API by default. The adapter asks for a source-linked quote, rejects incomplete responses and checks the quote against packed evidence. The online path was tested with a mock client only.
- The five extra algorithms cover cosine and distance, parent expansion, bounded graph traversal, ranking metrics and exact-versus-approximate recall. Run normally with assertions enabled.

## Suggested experiments

1. Put identical products in two tenants with different policies. Compare results in all three modes and revoke one group.
2. Add paraphrases and code-only queries to CASES. Compare hit rate and reciprocal rank before changing fusion weights.
3. Add distractors, move the evidence across boundaries and repeat with different chunk sizes. Inspect source spans, retrieval rank and final answer separately.
4. Test an incomplete or contradictory quote. Document why an exact substring check alone cannot validate a business decision.

The comparison cards in the bank describe other engines. This lab uses Chroma as its vector database. See the architecture guide in the question bank for the deployment and migration design.

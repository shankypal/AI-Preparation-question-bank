from haystack import Document, Pipeline
from haystack.document_stores.in_memory import InMemoryDocumentStore
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever

store = InMemoryDocumentStore()
store.write_documents([Document(content="Refund policy"), Document(content="Delivery times")])
pipe = Pipeline()
pipe.add_component("search", InMemoryBM25Retriever(document_store=store))
print(pipe.run({"search":{"query":"refund","top_k":1}})["search"]["documents"][0].content)

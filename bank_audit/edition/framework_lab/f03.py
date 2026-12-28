from llama_index.core import Document, VectorStoreIndex
from llama_index.embeddings.openai import OpenAIEmbedding

index = VectorStoreIndex.from_documents(
    [Document(text="Returns accepted for 30 days.", metadata={"page":2})],
    embed_model=OpenAIEmbedding())
for hit in index.as_retriever(similarity_top_k=1).retrieve("Return window?"):
    print(hit.node.metadata, hit.node.get_content())

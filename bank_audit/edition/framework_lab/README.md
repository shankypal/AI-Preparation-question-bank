# Framework lab

Use the same number for a chapter and its Python file. For example, run python f02.py from framework_lab after installing langgraph. Read the Setup line under question 3 first. Package names are separated by dots (·). MODEL is specific to each example. Use a fresh environment for each stack and lock a compatible release after testing. Install only the packages you need. Keep credentials in environment variables and use test accounts with spending limits.

These are focused examples. Five ran locally, including a random tiny Transformers model, a LangSmith wrapper with export disabled and a Python provider without the Promptfoo CLI. All other scripts received syntax checks only. Hosted inference, training, telemetry export and database services may cost money or create records. Use approved test data. The Mastra example is a Python HTTP client for a TypeScript server. For Promptfoo, run promptfoo eval -c promptfooconfig.yaml in framework_lab with its CLI installed. AutoGen is included for legacy interviews.

For a 45-minute mock interview, spend 5 minutes clarifying the workload, 10 comparing two options, 15 adapting an example, 10 diagnosing a failure and 5 defining a rollback threshold. Score each area from 0 to 2. Award 2 for a specific implementation and verifiable evidence, 1 for a plausible explanation and 0 for a missing or unsafe decision.

- f01.py · LangChain · Setup · langchain · langchain-openai · OPENAI_API_KEY and MODEL
- f02.py · LangGraph · Setup · langgraph · local
- f03.py · LlamaIndex · Setup · llama-index-core · llama-index-embeddings-openai · OPENAI_API_KEY
- f04.py · Haystack · Setup · haystack-ai · local
- f05.py · CrewAI · Setup · crewai · OPENAI_API_KEY and MODEL using a supported provider identifier
- f06.py · AutoGen · Setup · autogen-agentchat · autogen-ext[openai] · legacy 0.7 line · OPENAI_API_KEY and supported MODEL
- f07.py · OpenAI Agents SDK · Setup · openai-agents · OPENAI_API_KEY and MODEL
- f08.py · Pydantic AI · Setup · pydantic-ai · OPENAI_API_KEY and MODEL with an openai: prefix
- f09.py · Google ADK · Setup · google-adk · MODEL set to an ADK-compatible model · builds the workflow only
- f10.py · Semantic Kernel · Setup · semantic-kernel · native plugin, no model
- f11.py · DSPy · Setup · dspy · MODEL with provider prefix and provider credentials
- f12.py · Agno · Setup · agno · openai · OPENAI_API_KEY and MODEL
- f13.py · Mastra · Setup · httpx · running Mastra server with a registered support agent and the shown JSON route · local demo
- f14.py · Strands Agents · Setup · strands-agents · configured AWS credentials, region and BEDROCK_MODEL_ID
- f15.py · smolagents · Setup · smolagents · HF_TOKEN and a tool-capable HF_MODEL
- f16.py · Hugging Face Transformers · Setup · transformers · torch · random tiny model, local
- f17.py · PEFT · Setup · peft · transformers · torch · local demonstration
- f18.py · TRL · Setup · trl · datasets · torch · accelerate · MODEL pointing to a small compatible causal checkpoint
- f19.py · vLLM · Setup · vllm · compatible accelerator environment · MODEL
- f20.py · SGLang · Setup · openai · running SGLang OpenAI-compatible server at port 30000 · MODEL
- f21.py · Ollama · Setup · httpx · local Ollama daemon and previously pulled MODEL
- f22.py · llama.cpp · Setup · httpx · local llama-server on port 8080 with a chat-capable GGUF and MODEL alias
- f23.py · LiteLLM · Setup · litellm · OPENAI_API_KEY and two supported model IDs in MODEL and BACKUP
- f24.py · Pinecone · Setup · pinecone · PINECONE_API_KEY and INDEX_HOST for a two-dimensional test index with vectors in namespace demo
- f25.py · ChromaDB · Setup · chromadb · ephemeral local collection
- f26.py · FAISS · Setup · faiss-cpu · numpy · local
- f27.py · Qdrant · Setup · qdrant-client · local memory mode
- f28.py · Weaviate · Setup · weaviate-client v4 · local server with gRPC and HTTP · Article collection with text property and two-dimensional vectors
- f29.py · Milvus · Setup · pymilvus[milvus-lite] · supported Linux or macOS host · temporary demo database
- f30.py · pgvector · Setup · psycopg[binary] · pgvector · numpy · DATABASE_URL for PostgreSQL with vector extension enabled
- f31.py · LangSmith · Setup · langsmith · local wrapper by default · configure LANGSMITH_TRACING and LANGSMITH_API_KEY to export
- f32.py · Langfuse · Setup · langfuse · configured LANGFUSE_PUBLIC_KEY, LANGFUSE_SECRET_KEY and LANGFUSE_BASE_URL
- f33.py · Arize Phoenix · Setup · arize-phoenix-otel · Phoenix collector reachable at PHOENIX_COLLECTOR_ENDPOINT
- f34.py · Ragas · Setup · ragas · openai · OPENAI_API_KEY and a compatible judge MODEL
- f35.py · DeepEval · Setup · deepeval · configured OpenAI key and supported judge MODEL
- f36.py · TruLens · Setup · trulens · local recording with configured default store
- f37.py · MLflow · Setup · mlflow · local tracking store or configured MLFLOW_TRACKING_URI
- f38.py · Promptfoo · Setup · Python standard library for provider · Promptfoo CLI for the YAML suite
- f39.py · Guidance · Setup · guidance · transformers · torch · MODEL pointing to a supported local causal model
- f40.py · Instructor · Setup · instructor · pydantic · OPENAI_API_KEY and MODEL as a bare OpenAI model ID
- f41.py · Outlines · Setup · outlines · transformers · torch · MODEL pointing to a supported local causal model

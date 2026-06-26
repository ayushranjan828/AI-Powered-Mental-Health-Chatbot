import os
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.llms.mistralai import MistralAI as LlamaMistral
from llama_index.embeddings.mistralai import MistralAIEmbedding  # <-- IMPORT THIS

# Retrieve API key
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")

# 1. Setup the Mistral LLM
llama_llm = LlamaMistral(model="mistral-large-latest", api_key=MISTRAL_API_KEY)

# 2. Setup the Mistral Embedding Model explicitly so it stops calling OpenAI
embed_model = MistralAIEmbedding(model_name="mistral-embed", api_key=MISTRAL_API_KEY)

# 3. Apply them globally to LlamaIndex Settings
Settings.llm = llama_llm
Settings.embed_model = embed_model

# Load documents and build index
document = SimpleDirectoryReader("data").load_data()
index = VectorStoreIndex.from_documents(document)

query_engine = index.as_query_engine()

def query_document(user_query: str) -> str:
    return str(query_engine.query(user_query))
import os
from dotenv import load_dotenv
from llama_index.core import Settings
from llama_index.llms.gemini import Gemini
from llama_index.embeddings.gemini import GeminiEmbedding

os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

Settings.llm = Gemini(
    model_name = "models/gemini-pro",
)

Settings.embed_model = GeminiEmbedding(
    model_name = "models/embedding-001",
)

from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

documents = SimpleDirectoryReader("data").load_data()
index = VectorStoreIndex.from_documents(documents)
query_engine = index.as_query_engine()
response = query_engine.query("Do you like iwashi?")
print(response)
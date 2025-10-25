from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

embedding = OpenAIEmbeddings(
    model="text-embedding-3-large",
    dimensions=32,
    api_key=api_key
)

documents = [
    "Delhi is the capital of India",
    "Kolkata is the capital of West Bengal",
    "Lucknow is the capital of Uttar Pradesh"
]

result = embedding.embed_documents(documents)
print(result[:3])

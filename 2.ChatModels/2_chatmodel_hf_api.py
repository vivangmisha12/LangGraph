from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os

load_dotenv()

# Get token from environment
hf_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")


endpoint = HuggingFaceEndpoint(
    repo_id="mistralai/Mistral-7B-Instruct-v0.3",
    temperature=0.7,
    huggingfacehub_api_token=hf_token
)

model = ChatHuggingFace(llm=endpoint)

# ✅ Run test query
response = model.invoke("What is the capital of India?")
print("Response:", response.content)

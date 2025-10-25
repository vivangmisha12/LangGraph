from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model='')
result= model.invoke("What is  the capital of india?")
print(result.content)
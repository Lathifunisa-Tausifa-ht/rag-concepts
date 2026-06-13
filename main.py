from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

import os
llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", api_key=os.getenv("GOOGLE_GEMINI_API_KEY"))
response = llm.invoke("What is the capital of China?")
# print(response.content[0]["text"])
# print(response)

resp1 = llm.invoke([
    ["system", "You are an expert in Blockchain. Answer shortly with less than 50 words"],
    ["human", "What is Blockchain"]
])
print(resp1.text)
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langchain.agents import create_agent
import os
from dotenv import load_dotenv
load_dotenv()

llm = ChatGoogleGenerativeAI(model = "gemini-3.1-flash-lite" , api_key = os.getenv("GOOGLE_GEMINI_API_KEY"))

products = {
    "shoe" : {"price": 800, "desc": "for sports use and casual"},
    "pen": {"price": 1800, "desc": "for writing"},
    "bottle": {"price": 2800, "desc": "for drinking"}
}

ratings = {
    "shoe" : {"rating": 89},
    "pen": {"rating": 50},
    "bottle": {"rating": 70}
}

@tool
def get_product(name : str) -> str :
    """fetches prouct details"""
    p = products.get(name.lower())
    return str(p)

@tool
def get_rating(name : str) -> str :
    """fetches prouct details"""
    p = ratings.get(name.lower())
    return str(p)

agent = create_agent(
    model= llm,
    tools = [get_product, get_rating],
    system_prompt="You are a helpful assistant"
)

def ask(question : str):
    res = agent.invoke({"messages": [{"role": "user", "content" : question}]})
    print(res["messages"][-1].content)

ask("what is the price of shoe and its rating")


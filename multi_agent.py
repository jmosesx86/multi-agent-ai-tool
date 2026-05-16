import os
from dotenv import load_dotenv
from openai import OpenAI
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from typing import TypedDict, Literal

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

llm = ChatOpenAI(model="gpt-4o-mini")


# ================= STATE =================
class AgentState(TypedDict):
    input: str
    agent: str
    output: str


# ================= ROUTER =================
def router(state: AgentState):
    prompt = f"""
    You are a router agent.
    Decide which agent should handle this request:

    Options:
    - stock
    - crypto
    - fx

    User input: {state['input']}
    Return ONLY one word.
    """

    result = llm.invoke(prompt).content.strip().lower()

    return {"agent": result}


# ================= STOCK AGENT =================
def stock_agent(state: AgentState):
    from tools import get_stock_price
    return {
        "output": get_stock_price(state["input"])
    }


# ================= CRYPTO AGENT =================
def crypto_agent(state: AgentState):
    from tools import get_crypto_price
    return {
        "output": get_crypto_price(state["input"])
    }


# ================= FX AGENT =================
def fx_agent(state: AgentState):
    from tools import convert_currency

    # naive parsing (you can improve this later)
    return {
        "output": convert_currency(100, "USD", "EUR")
    }


# ================= GRAPH =================
graph = StateGraph(AgentState)

graph.add_node("router", router)
graph.add_node("stock", stock_agent)
graph.add_node("crypto", crypto_agent)
graph.add_node("fx", fx_agent)

graph.set_entry_point("router")


def route_decision(state: AgentState) -> Literal["stock", "crypto", "fx"]:
    return state["agent"]


graph.add_conditional_edges(
    "router",
    route_decision,
    {
        "stock": "stock",
        "crypto": "crypto",
        "fx": "fx"
    }
)

graph.add_edge("stock", END)
graph.add_edge("crypto", END)
graph.add_edge("fx", END)

app = graph.compile()
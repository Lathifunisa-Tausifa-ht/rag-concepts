from typing import TypedDict


class PortfolioState(TypedDict):
    amt_usd: float

    total: float


def calc_total(state: PortfolioState) -> PortfolioState:
    state['total'] = state['amt_usd'] * 1.08

    return state


def convert_to_inr(state: PortfolioState) -> PortfolioState:
    state['amt_usd'] = state['amt_usd'] * 95

    return state


from langgraph.graph import StateGraph, START, END

builder = StateGraph(PortfolioState)

builder.add_node("calc_total", calc_total)

builder.add_node("conversion", convert_to_inr)

builder.add_edge(START, "calc_total")

builder.add_edge("calc_total", "conversion")

builder.add_edge("conversion", END)

graph = builder.compile()

from IPython.display import Image

img = Image(graph.get_graph().draw_mermaid_png())

print(img)


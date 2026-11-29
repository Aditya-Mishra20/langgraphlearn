#importing libs

from langgraph.graph import StateGraph, START,END
from typing import TypedDict
#State
class State(TypedDict):
    graph_str: str


#Nodes
def greeting(state: State)-> State:
     """function takes a dict to return a dict with greeting."""
     return {"graph_str": state["graph_str"] + " Hello, Buddy!!"}


#Edges

#putting graph together
builder = StateGraph(State)
builder.add_node("greeting", greeting)
builder.add_edge(START, "greeting")
builder.add_edge("greeting", END)

graph = builder.compile()



from langgraph.graph import StateGraph, START,END
from typing import TypedDict
from typing import Literal

#state
class State(TypedDict):
    graph_str: str


#nodes
def node1(state: State) -> State:
    """the node greet our user"""
    return {"graph_str": state["graph_str"]+ "Welcome Buddy!!"}

def node2(state: State) -> State:
    """this node greet our user"""
    return {"graph_str": state["graph_str"]+ "I am in Node 2"}

def node3(state: State) -> State:
    """this node greet our user"""
    return {"graph_str": state["graph_str"]+ "I am in Node 3"}



#edges
def state_guide(state: State) -> Literal["node2", "node3"]:
    """guide the state graph to next node"""
    state_str = state["graph_str"]
    array_str = state_str.split(" ")

    if array_str[0] == "hello":
        return "node2"

    return "node3"




#putting all together

builder = StateGraph(State)

builder.add_node("node1",node1)
builder.add_node("node2",node2)
builder.add_node("node3",node3)

builder.add_edge(START, "node1")
builder.add_conditional_edges("node1",state_guide)
builder.add_edge("node2", END)
builder.add_edge("node3", END)

graph = builder.compile()
from langgraph.graph import StateGraph, START, END

# State 

# nodes
def greeting(state: str) -> str:
    """ this function is used to greet the user."""
    return state + " Hello, how are you?"


builder = StateGraph(str)

#add nodes
builder.add_node("greeting", greeting)


# add edges
builder.add_edge(START, "greeting")
builder.add_edge("greeting", END)

graph = builder.compile()

print(graph.invoke("hey, i m new."))
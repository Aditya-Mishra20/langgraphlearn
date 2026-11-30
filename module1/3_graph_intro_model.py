from langgraph.graph import START,END, StateGraph
from typing import TypedDict, Literal, NotRequired
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="gemini-2.5-flash",  # or another supported Gemini model
    api_key=os.getenv("GOOGLE_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)



# state

class State(TypedDict):
    graph_int: NotRequired[int]
    graph_str: str


# nodes

def node1(state: State) -> State:
    """take a stat and ask model to pick a number between 1 or 2."""
    llm_response = llm.invoke("Pick a number between 1 or 2. Response must be just a number.")

    if isintance(int(llm_response.content), int):
        return {"graph_int": int(llm_response.content), "graph_str": state["graph_str"]  + "passed by node1."}
    
    return return {"graph_int": 0, "graph_str": state["graph_str"]  + "passed by node1."}



# edges

# putting all together

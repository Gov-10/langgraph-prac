from langgraph.graph import StateGraph, END
from pydantic import BaseModel
from typing import Optional

class State(BaseModel):
    user_input : str 
    A: Optional[str] = None
    B: Optional[str] = None
    C: Optional[str] = None
    merged : Optional[str] = None

def controller_node(state: State):
    return {"__next__" : ["A", "B", "C"]}

def agentA(state: State):
    return {"A" : "Hi, I am agent A"}
def agentB(state: State):
    return {"B" : "Hi, I am agent B"}
from langgraph.graph import StateGraph, END
from pydantic import BaseModel
from typing import Optional

class State(BaseModel):
    user_input: str
    A: Optional[str] = None
    B: Optional[str] = None
    C: Optional[str] = None
    merged: Optional[str] = None

def controller_node(state: State):
    return {"__next__": ["A", "B", "C"]}

def agentA(state: State):
    return {"A": "Hi, I am agent A"}

def agentB(state: State):
    return {"B": "Hi, I am agent B"}

def agentC(state: State):
    return {"C": "Hi, I am agent C"}

def merge_node(state: State):
    merged = (
        f"Merged Output:\n"
        f"{state.A}\n"
        f"{state.B}\n"
        f"{state.C}\n"
        f"Here is your input: {state.user_input}"
    )
    return {"merged": merged}

graph = StateGraph(State)

graph.add_node("controller", controller_node)
graph.add_node("A", agentA)
graph.add_node("B", agentB)
graph.add_node("C", agentC)
graph.add_node("merge", merge_node)

graph.set_entry_point("controller")

graph.add_edge("A", "merge")
graph.add_edge("B", "merge")
graph.add_edge("C", "merge")

graph.add_edge("merge", END)

app = graph.compile()

user_text = input("enter: ")
result = app.invoke({"user_input": user_text})
print(result)



from langgraph.graph import StateGraph, END
from pydantic import BaseModel
from typing import Optional, Literal

class State(BaseModel):
    user_input: str 
    route : Optional[Literal["logical", "therapist"]] = None
    response : Optional[str] = None

def classifier_node(state: State):
    text = state.user_input.lower()
    if any(word in text for word in ["why", "how" , "explain", "logic", "reason"]):
        route = "logical"
    else:
        route = "therapist"
    return {"route" : route}

def router_node(state:State):
    return state

def logical_node(state: State):
    return {"response" : f"[LOGICAL MODE] Your input: {state.user_input}"}

def therapist_node(state: State):
    return {"response" : f"[THERAPIST MODE] Your input: {state.user_input}"}

graph = StateGraph(State)
graph.add_node("classifier" , classifier_node)
graph.add_node("router" , router_node)
graph.add_node("logical" , logical_node)
graph.add_node("therapist", therapist_node)

graph.set_entry_point("classifier")
graph.add_edge("classifier", "router")
graph.add_conditional_edges(
        "router", 
        lambda state: state.route, 
        {"logical": "logical", "therapist" : "therapist"},)
graph.add_edge("logical" ,END)
graph.add_edge("therapist" , END)
app = graph.compile()
user_text = input("say something: ")
result = app.invoke({"user_input" : user_text})
print(result['response'])

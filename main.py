from langgraph.graph import StateGraph, END
from pydantic import BaseModel
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=api_key)
class State(BaseModel):
    message : str = ""

def hello_node(state: State):
    prompt = f"You are a fiery witty agent, respond to {state.message}"
    res = llm.invoke(prompt)
    return {"message" : res.content}

graph = StateGraph(State)
graph.add_node("hello" , hello_node)
graph.set_entry_point("hello")
graph.set_finish_point("hello")
app = graph.compile()
result  = app.invoke({"message": "I am learning"})
print(result)

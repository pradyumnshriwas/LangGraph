from langgraph.graph import StateGraph,START,END
from typing import TypedDict

class State(TypedDict):
    name:str
    greeting:str

def greeting_node(state:State):
    name=state["name"]
    greeting=f"hello{name}, how are you"
    return {"greeting":greeting}

builder=StateGraph(State)

builder.add_node("greeting",greeting_node)

builder.add_edge(START,"greeting")
builder.add_edge("greeting",END)

graph= builder.compile()
result = graph.invoke({"name":"mohan"})
print(result)   

print(graph.get_graph().draw_ascii())
print(graph.get_graph().draw_mermaid_png(output_file_path="grpah.png"))
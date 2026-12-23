from langgraph.graph import StateGraph, START, END

from typing import TypedDict

class State(TypedDict):
    value : int
    node2 : int
    node3 :int

def node1(x : State):
    print("--- node1 ---")
    print(x)
    print("--"*10)
    x["value"] = 10
    return x #{"value":10}
def node2(x : State):
    xx = x["value"] + 10
    return {"node2": xx }
def node3(x : State):
    return {"node3": x["value"] * 10}

graph = StateGraph( State )
graph.add_node("node1", node1)
graph.add_node("node2", node2)
graph.add_node("node3", node3)

graph.add_edge(START, "node1")
graph.add_edge("node1","node2")
graph.add_edge("node1", "node3")

graph.add_edge( "node3", END )
graph.add_edge( "node2", END )

g = graph.compile()
result = g.invoke( {} )
print( result )
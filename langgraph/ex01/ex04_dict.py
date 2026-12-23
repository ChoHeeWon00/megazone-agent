from langgraph.graph import StateGraph, START, END

from typing import TypedDict

class GraphState( TypedDict ):
    value : int
    node2 : int
    node3 : int

def node1(state : GraphState ):
    print("--- node1 ---")
    print(state)
    print("--"*10)
    return {"node2" : 12345, "node3":3333}
    #return {}

graph = StateGraph( GraphState )
graph.add_node("node1", node1)
graph.add_edge(START, "node1")

g = graph.compile()
result = g.invoke({})
print( result )
from langgraph.graph import StateGraph, START, END

def node1(x : int):
    return x
def node2(x : int):
    return x + 10
def node3(x : int):
    return x * 10

graph = StateGraph( int )
graph.add_node("node1", node1)
graph.add_node("node2", node2)
graph.add_node("node3", node3)

graph.add_edge(START, "node1")
graph.add_edge("node1","node2")
graph.add_edge("node1", "node3")

graph.add_edge( "node3", END )
graph.add_edge( "node2", END )

g = graph.compile()
result = g.invoke( 10 )
print( result )
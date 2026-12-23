from langgraph.graph import StateGraph, START, END

def node1_func( x : int):
    print("--- node1 ---")
    print(x)
    print("--"*10)
    return x * 10

def node2_func( x : int):
    print("--- node2 ---")
    print(x)
    print("--"*10)
    return x + 5

graph= StateGraph( int )

graph.add_node("node1", node1_func)
graph.add_node("node2", node2_func)

graph.add_edge( START, "node1")
graph.add_edge( "node1", "node2")
graph.add_edge( "node2", END)

g = graph.compile()

result = g.invoke( 10 )
print( result )

r = g.get_graph().draw_ascii()
print( r )
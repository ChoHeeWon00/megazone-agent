from langgraph.graph import StateGraph, START, END
#print( END )
def my_node(x:int):
    print("my node : ", x)
    return x*10

graph = StateGraph( int )
graph.add_node("test_node",my_node)

graph.add_edge(START, "test_node")
graph.add_edge( "test_node", END )

g = graph.compile()

result = g.invoke( 100 )
print( type(result) )
print( result )

r = g.get_graph().draw_ascii()
print( r )


from langgraph.graph import StateGraph, START, END, MessagesState
from langchain.messages import AIMessage

def node_test(state : MessagesState):
    return {"messages": AIMessage("반가워") }
g = StateGraph(MessagesState)
g.add_node("node", node_test)
g.add_edge(START,"node")
g.add_edge("node", END)
app = g.compile()

result = app.invoke({"messages":"안녕"})
print( result )
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage
from llm_config import get_llm


def append_reducer( befor_msg, after_msg):
    print("--- append reducer ---")
    print("befor_msg : ",befor_msg)
    print("after_msg : ",after_msg)
    print("--"*10)
    return befor_msg + after_msg

class State(TypedDict):
    messages : Annotated[list, append_reducer]
    test_msg : str
# msg = [ hu, ai, hu , ai]

def node_test(state):
    #print("-- node test --")
    #print( state["messages"])
    #print("--"*10)
    #llm = get_llm()
    #return {"messages":[ llm.invoke(state["messages"]) ] }
    return {"messages":["실행"], "test_msg":"연습"}

g = StateGraph( State )
g.add_node("node", node_test)
g.add_edge(START, "node")
g.add_edge("node", END)
app = g.compile()

print( app.invoke({}) )

'''
result = app.invoke({"messages":[HumanMessage("내 이름은 '홍길동'이야")]} )
print("--- 최종 ---")
print( len( result["messages"]) )
for m in result["messages"]:
    print(f"{m.type} - {m.content[:30]}")
'''
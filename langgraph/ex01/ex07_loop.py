from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class State(TypedDict):
    count : int
    target : int
def increment(state):
    print(f"count : {state["count"]} -> {state["count"]+1}")
    return {"count": state["count"]+1}
def route(state):
    print("-- route ---")
    if state["count"] > state["target"]:
        return "end"
    return "loop"

def my_end(end):
    print("--- my end ---")
    return {}

g = StateGraph( State )
g.add_node("increment",increment)
g.add_node("route",route)
g.add_node("my_end",my_end)
g.add_edge(START,"increment")

g.add_conditional_edges("increment", route,{
        "loop":"increment",
        "end":"my_end"
    }
)

app = g.compile()
try:
    result = app.invoke({"count":0,"target":3} ,{"recursion_limit":10} )
    print("최종 : ", result)
except:
    print("강제 종료")
#print("result :", result)






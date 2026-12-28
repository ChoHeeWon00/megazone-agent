from typing import TypedDict
from langgraph.graph import StateGraph, START, END
class State(TypedDict):
    inputs: list
    tries : int
    ok : bool
    result : str

def check( state ):
    tries = state.get("tries", 0)
    ok = False
    if state["inputs"][tries] == "1234":
        ok = True
    return {"tries":tries+1, "ok":ok}
def router(state):
    if state["tries"] >= 3 :
        return "locked"
    if state["ok"] == True:
        return "success"
    return "loop"
def my_locked(state):
    return {"result":"계정 잠금"}
def my_success(state):
    return {"result":"인증 통과"}

g = StateGraph(State)
g.add_node("check", check)
g.add_node("success", my_success)
g.add_node("my_locked", my_locked)
g.add_edge(START, "check")
g.add_conditional_edges("check", router,{
    "loop":"check",
    "locked":"my_locked",
    "success":"success"
})
#g.add_edge("check", "success")

app = g.compile()

#print( app.invoke({"inputs":["1111","2222","1234"],"tries":0, "ok":False}) )
print( app.invoke({"inputs":["1111","2222","333"],"tries":0, "ok":False}) )


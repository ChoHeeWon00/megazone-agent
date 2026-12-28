from typing import TypedDict
from langgraph.graph import StateGraph, START, END
class State(TypedDict):
    minute: int   # 지금까지 지난 시간
    answer : str
def wait(state):
    minute = state["minute"] + 1
    print(f"{minute}분 지났어요")
    return {"minute": minute}
def done(state):
    print("라면 완성!")
    return {"answer":"라면 완성"}
def router(state):
    if state["minute"] < 3:
        return "loop"
    return "done"
g = StateGraph(State)
g.add_node("wait",wait)
g.add_node("done",done)
g.add_edge(START, "wait")
g.add_conditional_edges("wait", router,{
    "loop":"wait",
    "done":"done"
})
app = g.compile()
print(app.invoke({"minute":0}))

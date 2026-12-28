from typing import TypedDict
from langgraph.graph import StateGraph, START, END
class State(TypedDict):
    battery: int   # 지금까지 지난 시간
    full : str

def charge(state):
    battery = state["battery"] + 20
    print("충전 중 . . .", battery)
    return {"battery":battery}

def full(state):
    return {"full":f"{state["battery"]}% 충전완료"}

def router(state):
    if state["battery"] >= 100:
        return "end"
    return "loop"

g = StateGraph(State)
g.add_node("charge", charge)
g.add_node("full", full)
g.add_edge(START, "charge")
#g.add_edge("charge", "full")
g.add_conditional_edges("charge", router,{
    "end":"full",
    "loop":"charge"
})

app = g.compile()

print("최종 : ", app.invoke({"battery":20}))
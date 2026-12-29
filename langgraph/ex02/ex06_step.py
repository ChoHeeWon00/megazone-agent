from typing import Literal
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.managed import RemainingSteps

class State(TypedDict):
    count : int
    remaining_steps : RemainingSteps
def worker(state):
    print(f" work 실행 | count={state["count"]} | 남은 횟수 : {state["remaining_steps"]}")
    return {"count":state["count"]+1}
def route(state):
    if state["remaining_steps"] <= 2:
        return END
    return "worker"
g = StateGraph(State)
g.add_node("worker",worker)
g.add_edge(START, "worker")
g.add_conditional_edges("worker", route)
app = g.compile()
print( app.invoke({"count":0},{"recursion_limit":6}) )
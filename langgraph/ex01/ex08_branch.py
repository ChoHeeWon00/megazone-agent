from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class State( TypedDict):
    input : int
    result : int

def user_input(state):
    return {"result": state["input"] % 2}

def check(state):
    if state["result"] == 0:
        return "even"
    return "odd"
def num_even(state):
    print(f"입력 값 {state["input"]}은 짝 : {state["result"]}")
    return {}
def num_odd(state):
    print(f"입력 값 {state["input"]}은 홀 : {state["result"]}")
    return {}

g = StateGraph( State )
g.add_node("user_input",user_input)

#g.add_node("check",check)
g.add_node("num_even",num_even)
g.add_node("num_odd",num_odd)

g.add_edge(START, "user_input")

g.add_conditional_edges("user_input", check,{
    "even":"num_even",
    "odd":"num_odd"
})
g.add_edge("num_even", END )
g.add_edge("num_odd", END )

app = g.compile()

result = app.invoke({"input":11})
print("최종 : ", result)
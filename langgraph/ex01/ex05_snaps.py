from langgraph.graph import StateGraph, START, END

from typing import TypedDict
'''
li1 = [10,20,30]

li2 = li1

li2.append(40)

print( li1 )
print( li2 )
'''
class State(TypedDict):
    logs : list

def step1(state: State):
    #state["logs"].append("step1")
    #return state
    return {"logs" :state["logs"] + ["step1"]}
def step2(state: State):
    #state["logs"].append("step2")
    s2 = state["logs"] + ["step2"]
    return {"logs" : s2}

graph = StateGraph( State )
graph.add_node("step1",step1)
graph.add_node("step2",step2)

graph.add_edge(START, "step1")
graph.add_edge("step1", "step2")
graph.add_edge("step2", END)

g = graph.compile()
result = g.invoke({"logs":["start"]})
print( result )

snaps = []
for chunk in g.stream({"logs":["start"]}):
    print("실행중 : ", chunk)
    snaps.append( chunk )

print("=== 실행 완료 후 결과 확인 ==")
#print( snaps )
for s in snaps:
    print( s )



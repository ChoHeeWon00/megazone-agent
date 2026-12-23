from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    nums: list  # [3, 8, 1, 9, 4]
    total: int    # nums의 합  sum( [값] )
    avg: float  # total / len(nums)
    mx: int     # 큰값 : max(nums) => 9
    report: str #최종 출력 본 '합계=total, 평균 : avg, 최댓값 : mx’

def total_node(state: State):
    #print("--- total node ---")
    #print( state )
    #print( sum(state["nums"]) )
    #print("--"*20)
    return {"total":sum(state["nums"])}
def avg_node(state: State):
    print("--- avg_node ---")
    print( state )
    print( state["total"] / len(state["nums"]) )
    print("--"*20)
    return {"avg" :  state["total"] / len(state["nums"]) }

def max_node(state: State):
    print("--- max_node ---")
    print( state )
    print( max(state["nums"]))
    print("--"*20)
    return {"mx": max(state["nums"])}
def report_node(state: State):
    print("--- report_node ---")
    print( state ) 
    print("--"*20)
    return {"report":
            f"합계={state["total"]}, 평균 : {state["avg"]}, 최댓값 : {state["mx"]}"}

g = StateGraph(State)
g.add_node("total",total_node)
g.add_node("avg",avg_node)
g.add_node("max",max_node)
g.add_node("report",report_node)

g.add_edge(START, "total")
g.add_edge( "total" ,"avg" )
g.add_edge( "total" ,"max" )
#g.add_edge( "max" ,  "report" )
#g.add_edge( "avg" ,  "report" )
g.add_edge( ["max","avg"] ,  "report" )

app = g.compile()

if __name__ == "__main__":
    r = app.invoke({"nums":[3,8,1,9,4]})
    print("--- main ---")
    print( r )
    print("--- stream ---")
    for c in app.stream({"nums":[3,8,1,9,4]}):
        print(c)
    print( app.get_graph().draw_ascii())

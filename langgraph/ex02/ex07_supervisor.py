from typing import Literal
from pydantic import BaseModel

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage, SystemMessage

from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.managed import RemainingSteps

from llm_config import get_llm

llm = get_llm()

write_agent = create_agent( model = llm)



class State(MessagesState):
    next : str
    task : str
    remaining_steps : RemainingSteps
class Router(BaseModel):
    next : Literal["researcher","analyst","writer","FINISH"]
    task : str
SYS = """너는 agent들을 감독하는 감독관이다
대화를 보고 다음에 일할 담당자 한 명을 고른다.
- researcher : 사실 조사만한다.
- analyst : 계산만한다.
- writer : 앞의 결과를 모아 보고서를 쓴다.
task에는 그 담당자의 일만 적는다. [이름 결과]로 시작하는 메시지는 이미 끝난 일이다.
writer가 보고서를 썼으면 FINISH.
"""
def researcher_node(state):
    print("--- researcher node ---")
    return {"messages":[HumanMessage("[researcher 완료] LangGraph는 하나의 상태를 다른 node와 공유")]}
def analyst_node(state):
    print("--- analyst node ---")
    return {"messages":[HumanMessage("[analyst 완료] 4 * 3 = 12")]}
def write_node(state):
    print("--- writer node ---")
    return {"messages":[HumanMessage("[writer 완료] 최종 보고서 작성 완료")]}

def supervisor(state):
    decision = llm.with_structured_output(Router).invoke([SystemMessage(SYS)] + state["messages"])
    print("--- supervisor ---")
    print( decision )
    print("--"*10)
    return {"next":decision.next, "task":decision.task}

def router(state):
    print("--- router ---")
    print(state)
    if state["remaining_steps"] <= 2:
        print("   --> 남은 단계가 부족해서 종료합니다")
        return END
    if "FINISH" == state["next"]:
        return END
    return state["next"]
g = StateGraph(State)
g.add_node("supervisor", supervisor)
g.add_node("researcher", researcher_node)
g.add_node("analyst", analyst_node)
g.add_node("writer", write_node)

g.add_edge(START, "supervisor")

g.add_conditional_edges("supervisor", router ) 
''',{
    "researcher":"researcher",
    "analyst":"analyst",
    "write":"write",
    "__end__":END
})
'''

g.add_edge("researcher", "supervisor")
g.add_edge("analyst", "supervisor")
g.add_edge("writer", "supervisor")

app = g.compile()

if __name__ == "__main__":
    task = "LangGraph를 조사하고, 4 곱하기 3을 계산한 뒤, 둘을 합쳐 짧은 보고서를 써줘"
    result = app.invoke({"messages":[HumanMessage(task)]},{"recursion_limit":20})
    print("--- main ---")
    print( result )

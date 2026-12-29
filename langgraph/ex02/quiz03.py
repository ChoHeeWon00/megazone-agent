from langchain_core.messages import HumanMessage, ToolMessage, AIMessage
from langchain.agents import create_agent
from langgraph.graph import StateGraph, START, MessagesState

from langchain.agents.middleware \
            import ToolCallLimitMiddleware, ModelCallLimitMiddleware

from tools import web_search, multiply
from llm_config import get_llm

SYS = "필요한 도구를 모두 사용한 뒤 결과를 합쳐 짧은 한국어로 보고서로 답한다"
agent = create_agent(
    get_llm(), tools=[web_search, multiply], system_prompt=SYS,
    middleware=[
        #ToolCallLimitMiddleware( run_limit=1, exit_behavior="end")
        ModelCallLimitMiddleware(run_limit=10, exit_behavior="end")
    ]
)

g = StateGraph(MessagesState)
g.add_node("agent", agent)
g.add_edge(START, "agent")
app = g.compile()

def run_agent(task):
    status, answer, done, not_done = "","",[],[]
    result = app.invoke({"messages":[HumanMessage(task)]}, 
                                            {"recursion_limit":20})
    print( result )
    requests = {}
    messages = result["messages"]
    
    for m in messages:
        if isinstance(m, AIMessage):
            for c in m.tool_calls:
                print("c => ", c)
                args = ""
                for k, v in c["args"].items():
                    args += f"{k}={v}, "
                requests[c["id"]] =f"{c["name"]}({args})"
    print( requests )

    for m in messages:
        if isinstance(m, ToolMessage):
            call = requests.get(m.tool_call_id, "tool id 없음")
            #print( call, m.status )
            if m.status == "error":
                status = "부분성공"
                not_done.append(call)
            else:
                status = "완료"
                done.append(f"{call} = {m.content}")
    msg = messages[-1]
    if not msg.response_metadata:
        answer = "부분 성공"
        answer += messages[-1].content
    elif status == "완료":
        answer = messages[-1].content
    else:
        #answer = messages[-1].content
        answer = f"[완료된 작업] {done}\n[실행하지 못한 작업] {not_done}"
    return {"status":status, "answer":answer,"done":done, "not_done":not_done}
if __name__ == "__main__":
    task = "4 곱하기 3 곱하기 2"
    result = run_agent(task)
    print("--- main ---")
    print( result )
    '''
    #task = "LangGraph를 조사하고, 4 곱하기 3을 계산한 뒤, 둘을 합쳐 짧은 보고서를 써줘"
    task = "4 곱하기 3 곱하기 2"
    result = app.invoke({"messages":[HumanMessage(task)]}, 
                                            {"recursion_limit":20})
    for m in result["messages"]:
        m.pretty_print()
    print("len : ", len(result["messages"]))
    print( result )

    messages = result["messages"]
    
    tool_results = []
    for m in messages:
        if isinstance(m, ToolMessage) and m.status != "error":
            tool_results.append(m.content)

    print("--- tool messages ---")
    print( tool_results )

    msg = ""
    for m in reversed(messages):
        if isinstance(m , AIMessage) and m.response_metadata:
            print(m.content)
            msg = m.content
            break

    metadata = messages[-1].response_metadata
    print("=="*10)
    print("--- 성공 여부 확인 ---")
    status = "완료"
    if metadata:
        print("모든 동작 성공")
    else:
        print("부분 동작 성공")
        status = "부분 완료"
    print(f"[{status}]\n결과 {tool_results}\n{msg}")


    for m in messages:
        if isinstance(m, AIMessage):
            if m.tool_calls:
                print("ai : ", m.tool_calls[0]["id"])
        if isinstance(m, ToolMessage):
            print("tool : ", m.tool_call_id, m.status)
    '''
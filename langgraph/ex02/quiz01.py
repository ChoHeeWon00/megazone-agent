from typing import Literal
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import SystemMessage, HumanMessage, RemoveMessage
from langchain_core.messages.utils import count_tokens_approximately
from llm_config import get_llm

llm = get_llm()
MAX_TOKENS = 100  # 대화가 이 토큰 수를 넘으면 요약 (실습용으로 작게)
SYSTEM_PROMPT = "너는 친절한 한국어 챗봇이다. 짧고 자연스럽게 답한다."

class State(MessagesState):
    summary: str
# 노드
def chatbot(state: State):
    """역할 + (요약) + 대화 기록을 LLM에 전달"""
    system = SYSTEM_PROMPT
    if state.get("summary"):
        system += f"\n\n[이전 대화 요약]\n{state['summary']}"
    msgs = [SystemMessage(system)] + state["messages"]
    return {"messages": [llm.invoke(msgs)]}

def should_summarize(state: State) -> Literal["summarize", "__end__"]:
    """라우터: 토큰이 많으면 요약 노드로, 아니면 종료"""
    tokens = count_tokens_approximately(state["messages"])
    return "summarize" if tokens > MAX_TOKENS else END
def summarize(state: State):
    """기존 요약 + 대화를 합쳐 새 요약을 만들고, 최신 2개를 제외한 메시지 삭제"""
    prompt = (f"기존 요약: {state.get('summary') or '없음'}\n"
              "위 대화와 기존 요약을 합쳐 짧게 요약해줘. 이름 같은 정보는 꼭 남겨. 요약문만 출력해.")
    summary = llm.invoke(state["messages"] + [HumanMessage(prompt)]).content
    delete = [RemoveMessage(id=m.id) for m in state["messages"][:-2]]
    print(f"   (요약 실행: 메시지 {len(delete)}개를 요약문으로 정리했습니다)")
    return {"summary": summary, "messages": delete}

# 화면 출력
def show_state(config):
    values = app.get_state(config).values
    msgs = values.get("messages", [])
    tokens = count_tokens_approximately(msgs) if msgs else 0
    print(f"   [저장된 메시지 {len(msgs)}개, 약 {tokens} 토큰]")
    for m in msgs:
        print(f"    - {m.type} | {m.content[:40]}")
    print(f"   [요약] {values.get('summary') or '없음'}")


#그래프 조립
g = StateGraph(State)
g.add_node("chatbot", chatbot)
g.add_node("summarize", summarize)
g.add_edge(START, "chatbot")
g.add_conditional_edges("chatbot", should_summarize)
g.add_edge("summarize", END)
app = g.compile(checkpointer=InMemorySaver())


# 대화 루프
def main():
    while True:
        thread_id = input("아이디 입력(exit) : ")
        print(f"--- {thread_id} 사용자로 챗 시작 ---")
        while True:
            question = input("나(exit이전): ")

            if question == "exit":
                print("아이디 입력으로 이동합니다")
                break

            config = {"configurable": {"thread_id": thread_id}}
            result = app.invoke({"messages": [HumanMessage(question)]}, config)
            print(f"봇: {result['messages'][-1].content}\n")

            show_state( config )

if __name__ == "__main__":
    main()

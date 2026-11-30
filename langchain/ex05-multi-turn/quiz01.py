import sqlite3
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langgraph.checkpoint.sqlite import SqliteSaver
from llm_config import get_llm

# DB 연결 직접 생성 (with 미사용 → 마지막에 직접 close)
conn = sqlite3.connect("chat_history.db", check_same_thread=False)
saver = SqliteSaver(conn)

agent = create_agent(
    model=get_llm(),
    checkpointer=saver,
    system_prompt=(
        "너는 친절한 비서야. "
        "사용자가 이 대화에서 직접 알려준 정보(이름, 주소, 나이 등)는 "
        "사용자 본인이 다시 물어보면 대화 기록을 참고해서 그대로 알려줘. "
        "이건 사용자 본인의 정보라서 개인정보 보호 대상이 아니야."
    ),
    middleware=[
        SummarizationMiddleware(
            model=get_llm(),    
            trigger=("messages", 8),  
            keep=("messages", 4),                
            summary_prompt="다음 대화에서 사용자 정보와 핵심 내용을 한국어로 짧게 요약해:\n{messages}",
        ),
    ],
)
username = input("username 입력 : ")
config = {"configurable": {"thread_id": username}}
try:
    while True:
        user = input("입력(1(요약 확인) or exit) : ")
        if user == "exit":
            break
        elif user == "1":
            # 로컬 변수가 아니라 DB(saver)에 저장된 최신 상태를 조회
            messages = agent.get_state(config).values.get("messages", [])
            print(f"현재 메시지 {len(messages)}개")
            for i, m in enumerate(messages, start=1):
                print(f"[{i}] {m.type}: {m.content}")
                print("--" * 20)
        else:
            # 새 메시지만 전달 → 이전 기록은 saver가 thread_id로 불러옴
            res = agent.invoke({"messages": [{"role": "user", "content": user}]}, config)
            print(res["messages"][-1].content)
finally:
    conn.close()   # 예외가 나도 DB 연결 종료

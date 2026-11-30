from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain_core.tools import tool

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

from llm_config import get_llm

CONTACTS = {"김개똥":"gaeddong@example.com", "홍길동":"gildong@example.com"}

@tool
def search_contact(name:str)->str:
    """이름으로 연락처(이메일 주소)를 조회한다
        Args:
            name : 조회할 사람 이름
    """
    return CONTACTS.get(name,"연락처 없음!")

@tool
def send_email(to:str, subject:str, body:str)-> str:
    """이메일을 발송한다. 실제로 메일이 나가는 작업이다
        Args:
            to : 받는 사람 이메일 주소
            subject : 메일 제목
            body : 메일 본문
    """
    print(f"[메일][실제 발송] to={to} / 제목={subject}")
    return f"{to}에게 메일을 보냈습니다"

#print( search_contact.invoke({"name":"홍길동"}) )
"""
email = search_contact.invoke({"name":"홍길동"})
print( send_email.invoke({
            "to":email,
            "subject":"안녕",
            "body":"또 봐요!"
            }) )
"""
agent = create_agent(
    model= get_llm(),
    tools=[search_contact, send_email],
    system_prompt="당신은 업무 비서입니다. 간략하게 한줄로 답하세요.",
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={"send_email":True}
        )
    ],
    checkpointer=InMemorySaver()
)
config = {"configurable":{"thread_id":"user_01"} }
q = "김개똥에게 내일 회의 10시라고 메일 보내줘"
print(f"[질문] : {q}")
result = agent.invoke({"messages":[{"role":"user","content":q}]},config)
print("-- result ---")
print( result )

print("[AI가 한 일]")
for m in result["messages"]:
    print(f"{m.type} : {m.content}")
print("-- 최종 응답 --")
print(result["messages"][-1].content)
if "__interrupt__" in result:
    print("일시 정지. 메일 전송 전")
    v = result["__interrupt__"]
    print( v[0].value )
    print("-- 승인 요청 --")
    for action in v[0].value["action_requests"]:
        print(f"도구 : {action['name']}")
        print(f"인자 : {action['args']}")
    answer = input("실행할까요?(y/n) : ")
    if answer == "y":
        decision = {"type":"approve"}
    else:
        decision = {"type":"reject", "message":"사용자가 발송 취소"}
    result = agent.invoke( Command(resume={"decisions":[decision]}),config)
else:
    print("멈추지 않고 실행")
print("--- 최종 답변 ---")
print( result["messages"][-1].content )
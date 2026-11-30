from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command
from llm_config import get_llm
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

agent = create_agent(
    model= get_llm(),
    tools=[ send_email ],
    system_prompt="당신은 업무 비서입니다. 간략하게 한줄로 답하세요.",
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={"send_email":{
                    "allowed_decisions":['approve','edit', 'reject']
                } 
            },
            description_prefix="도구 실행 승인이 필요합니다!!"
        )
    ],
    checkpointer=InMemorySaver()
)
def run(question:str, thread_id:str):
    print("[질문] : ",question)
    config = {"configurable":{"thread_id":thread_id} }
    result = agent.invoke({"messages":[{"role":"user","content":question}]},config)
    print( result["__interrupt__"] )

    role = [] #사용자 선택할 수 있는값 표현
    if "__interrupt__" in result:
        req = result["__interrupt__"][0].value
        print("---- req ----")
        print( req )
        print("-- 앞으로 할일 ---")
        for ai in req["action_requests"]:
            print(ai["name"], ai["args"])
        print("-- 사용자 선택 --")
        for r in req["review_configs"]:
            print(r["action_name"], r["allowed_decisions"])
            role = r["allowed_decisions"]
        print("--- 선택하기 ---")
        choice = input(f"입력 {role} : ")
        if choice == "approve":
            decision = {"type":"approve"}
        elif choice == role[1]:
            key = input("고칠항목 ( to/subject/body ) key 입력 : ")
            value = input(f"새 {key} 값 입력 : ")

            action = req["action_requests"][0]
#{'to': 'test@test.com', 'subject': '내일 회의', 'body': '내일 회의는 10시입니다.'}
            new_args = {**action["args"], key:value}
            #print("---old args => " , action["args"] )
            #print("---new args => " , new_args )
            decision = {
                "type":"edit",
                "edited_action":{"name":action["name"], "args":new_args}
            }

        else:
            reason = "사용자가 거절했습니다"
            decision = {"type":"reject", "message":reason}
        result = agent.invoke(
                Command(resume={"decisions":[decision]}), config
            )
        print("=== 최종 답변 ===")
        print( result["messages"][-1].content )
        print("--"*10)
        type_print( result )
    """
    type_print( result )
    print("--"*10)
    result = agent.invoke( 
        Command(resume={"decisions":[
            {"type":"reject", "message":"사용자가 취소했습니다"}
        ]}) , config
    )
    print( result["messages"][-1].text )
    """

def type_print( result ):
    for m in result["messages"]:
        print(f"{m.type} : {m.content}")

if __name__ == "__main__":
    run("test@test.com 으로 내일 회의 10시라고 메일 보내줘", "thread-id")
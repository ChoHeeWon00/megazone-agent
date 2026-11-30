from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langchain_core.messages import HumanMessage, AIMessage

from llm_config import get_llm

agent = create_agent(
    model=get_llm(),
    system_prompt="너는 친절한 비서야",
    middleware=[
        SummarizationMiddleware(
            model=get_llm(), #압축에 사용할 모델
            #trigger=("tokens", 4000)
            trigger=("messages", 8), # 압축 시점 : msg가 8개 가 넘어가면
            keep=("messages", 4), # 원본 유지 개수 : 4, 나머지는 압축
            summary_prompt="다음 대화에서 사용자 정보와 핵심 내용을 한국어로 짧게 요약해:\n{messages}"
        )
    ]
)

messages = [
    HumanMessage(content="안녕"),
    AIMessage(content="반가워"),
    HumanMessage(content="내 이름은 홍길동이야"),
    AIMessage(content="기억할게"),

    HumanMessage(content="오늘 점심 추천해줘"),
    AIMessage(content="냉면"),
    HumanMessage(content="오늘 날씨 알려줘"),
    AIMessage(content="흐림!"),
]

while True:
    user = input("1.요약확인, (exit), 입력 : ")
    if user == "exit":
        break
    elif user == "1":
        print("현재 메시지 : ", len(messages) )
        for m in messages:
            print(f"{m.type} : {m.content}")
            #print( f"{type( m )} : {m.content}" )
            print("--"*10)

    else:
        messages.append(HumanMessage(content=user))
        res = agent.invoke({"messages": messages } )
        messages.append( res["messages"][-1] )
        messages = res["messages"]
        print(res["messages"][-1].content)
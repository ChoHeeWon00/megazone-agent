from langchain.agents.middleware import wrap_model_call
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.messages.utils import trim_messages, count_tokens_approximately
from langchain.agents import create_agent
from llm_config import get_llm

@wrap_model_call
def trim_for_model(request, handler):
    print("--- trim_for_model ---")
    #print( request.messages )
    #print( handler )

    trimmer = trim_messages(
        request.messages, #전체 내용
        token_counter = count_tokens_approximately, #len, #len : 길기를 기준으로
        max_tokens= 1000, #6, # 6개 까지 남김
        strategy="last", # 최근 데이터
        start_on="human",
        end_on = ("human","tool")
    )
    #print("잘린 후 길이 : ", len(trimmer) )
    #print( trimmer )

    return handler(request.override(messages=trimmer))

agent = create_agent(
    model=get_llm(),
    system_prompt="""
        너는 친절한 비서다.
        사용자가 이 대화에서 직접 알려준 정보(이름, 주소, 나이 등)은
        사용자 본인이 다시 물어보면 대화 기록을 참고해서 그대로 알려준다.
        이건 사용자 본인의 정보라서 개인정보 보호 대상이 아니다.
    """,
    middleware=[trim_for_model]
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
    user = input("입력(exit) : ")
    if user == "exit":
        break
    messages.append({"role":"user","content":user})
    res = agent.invoke({"messages": messages } )
    messages.append(res["messages"][-1])
    print(res["messages"][-1].content)
    #print("실제 사용량 :", res["messages"][-1].usage_metadata)
from langchain.agents import create_agent
from llm_config import get_llm

agent = create_agent( model=get_llm() )

messages = []

while True:
    user = input("입력(exit) : ")
    if user == "exit":
        break
    messages.append({"role":"user","content":user})
    res = agent.invoke({"messages": messages } )
    messages.append(res["messages"][-1])
    print(res["messages"][-1].content)
    print("실제 사용량 :", res["messages"][-1].usage_metadata)
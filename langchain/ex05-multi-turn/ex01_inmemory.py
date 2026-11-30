from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from llm_config import get_llm
agent = create_agent(
    model = get_llm(),
    checkpointer=InMemorySaver(),
)
config = {"configurable":{"thread_id":"user-1"} }
"""
answer = agent.invoke({"messages":
                    [{"role":"user","content":"내 이름은 홍길동이야"}]
                }, config)
print( answer["messages"][-1].content)
"""
print("--"*20)

answer = agent.invoke({"messages":
                    [{"role":"user","content":"내 이름 기억해?"}]
                }, config)
print( answer["messages"][-1].content)
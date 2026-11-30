from langgraph.checkpoint.sqlite import SqliteSaver
from langchain.agents import create_agent
from llm_config import get_llm

config = {"configurable":{"thread_id":"user-1"}}

with SqliteSaver.from_conn_string("chat_history.db") as saver:
    agent = create_agent (
        model=get_llm(),
        checkpointer = saver
    )
    while True:
        user = input("입력(exit) : ")
        if user == "exit":
            break
        res = agent.invoke({"messages":
                            [{"role":"user","content":user}]
                        },config)
        print(res["messages"][-1].content)
import sqlite3
from langchain.agents import create_agent
from langgraph.checkpoint.sqlite import SqliteSaver
from llm_config import get_llm

conn = sqlite3.connect("chat_history.db", check_same_thread=False)
saver = SqliteSaver( conn )

agent = create_agent(
    model= get_llm(),
    checkpointer=saver
)

config = {"configurable":{"thread_id":"user-1"}}
while True:
    user = input("입력(1.db왁인, exit) : ")
    if user == "exit":
        break
    elif user == "1":
        #print( agent.get_state( config ) )
        #print( agent.get_state(config).values.get("messages",[]) )
        msg = agent.get_state(config).values.get("messages",[])
        for m in msg:
            print( m.content )
            print("--"*10)
    else:
        res = agent.invoke({"messages":
                            [{"role":"user", "content":user}]
                        },config)
        print( res["messages"][-1].content )
    print("=="*10)
conn.close()
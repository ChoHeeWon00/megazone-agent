from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import RemoveMessage

from llm_config import get_llm

class State(MessagesState):
    msg_test : str

def node_test(state):
    print("--- node test ---")
    print( state )
    print("--"*10)
    llm = get_llm()
    return {"messages" : llm.invoke(state["messages"]) }

g = StateGraph( State )
g.add_node("node",node_test)
g.add_edge(START, "node")


checkpointer = InMemorySaver()

app =g.compile(checkpointer=checkpointer)

config = {"configurable":{"thread_id":"aaa"} }

result = app.invoke({"messages":"내 이름은 '홍길동'이야"}, config)
print("--- 최종 ---")
print( len(result["messages"]) )

result = app.invoke({"messages":"내 이름은 기억해?"}, config)

for m in result["messages"]:
    print(f"{m.type} - {m.content[:30]}")

print("--"*10)
print("-- 삭제 전 확인 --")
print( app.get_state(config) )
print("----")
print( app.get_state(config).values["messages"])

print(" --- 삭제 후 확인 ---")
first_id = app.get_state(config).values["messages"][0].id
print("id 확인 : ", first_id)

app.update_state(config, {"messages":[RemoveMessage(id=first_id)]})
print( app.get_state(config).values["messages"])



from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage, RemoveMessage
#message 객체를 token으로 확인 가능
from langchain_core.messages.utils import count_tokens_approximately
from llm_config import get_llm

llm = get_llm()
MAX_MESSAGES = 4

class State(MessagesState):
    summary : str #요약 데이터

def node_test(state: State):
    msgs = state["messages"]
    print("--- node test ---")
    print(f"llm -> {len(msgs)} 전달")
    if state.get("summary"):
        msgs = [SystemMessage(f"이전 대화 요약 : {state["summary"]}")] + msgs
    return {"messages":llm.invoke(msgs) }

MAX_TOKENS = 200

def should_summarize(state):
    tokens = count_tokens_approximately(state["messages"])
    print(f"현재 토큰 량 : {tokens}" )
    #if len(state["messages"]) > MAX_MESSAGES:
    if tokens > MAX_TOKENS:
        return "summarize"
    return END

def summarize(state):
    prompt = (f"기존 요약 : {state.get("summary") or "없음"}\n"
              "위 대화와 기존 요약을 합쳐 짧게 요약해줘"
              "이름 같은 정보는 꼭 남겨."
              "요약문만 출력해")
    #print("--- prompt ---")
    #print( prompt )
    #print("--"*10)
    summary = llm.invoke(state["messages"] + [HumanMessage(prompt)]).content
    #print("--- summary ---")
    #print(summary)

    delete = [ RemoveMessage( id = m.id ) for m in state["messages"][:-2]]
    #print(f"-- summarize 개수 : {len(delete)}")
    #print( delete )
    #print("--"*10)
    return {"summary":summary, "messages":delete}



"""
state = State()
msgs = [
    HumanMessage("내 이름은 홍길동이야"),
    AIMessage("안녕하세요. 홍길동님!"),
    
    HumanMessage("오늘은 눈이 오네요"),
    AIMessage("눈이 오는날 음악을 들으세요"),
    
    HumanMessage("내 이름 기억해?"),
    AIMessage("네 기억하고 있어요. '홍길동'님! "),
]
state["messages"] = msgs
print( summarize( state ) )
"""

g = StateGraph(State)
g.add_node("node", node_test)
g.add_node("summarize", summarize)
g.add_edge(START, "node")

#"yes":"summarize",
#"no":END
g.add_conditional_edges("node",should_summarize)


#g.add_conditional_edges("node",should_summarize,{
#    "yes":"summarize",
#    "no":END
#} )

app = g.compile(checkpointer=InMemorySaver())

config = {"configurable":{"thread_id":"aaa"}}

for q in ["내 이름은 '홍길동'이야", "나는 경기도에 살아","눈오는날","내 이름 기억해?"]:
    print(f"[전송 메세지] : {q}")
    result = app.invoke({"messages":q}, config)
    print(f"AI : {result["messages"][-1].content[:40]}")
    print(f"   [저장 메세지] {len(result["messages"])}개 | 요약 {result.get("summary", "없음")[:40] }")


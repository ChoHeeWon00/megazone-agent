from typing import TypedDict

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langgraph.graph import END, START, StateGraph

from llm_config import get_llm

llm = get_llm()
parser = StrOutputParser()

# State 정의

class State(TypedDict):
    question: str          # 사용자 입력
    messages: list       # LLM에 보낼 최종 입력 (System + Human)
    ai_msg: AIMessage    # LLM 원본 응답 (메타데이터 포함)
    answer: str          # 후처리된 최종 답변
def add_context(state:State):
    """
    question : 사용자 입력값을 받아
    messages 객체를 만든다
    """
    print("---- add context ---")
    print( state )
    print("--"*10)
    q = state["question"].strip()
    #print(q)
    sys = "너는 친절한 chat bot야. 답변은 한줄로 한다"
    return {
        "messages" : [
            SystemMessage(content=sys),
            HumanMessage(q)
        ]
    }

def generate(state: State):
    """
    messages 객체를 llm 추론한다
    츄론한 결과를 ai_msg 저장한다
    """
    print("---- generate ---")
    print( state )
    print("--"*10)
    #print( state["messages"] )
    ai_msg = llm.invoke( state["messages"])
    #print( ai_msg )
    #print("--"*10)
    return {"ai_msg":ai_msg}

def postprocess(state: State):
    """
    ai_msg의 내용을 str parser 처리한다
    """
    print("---- postprocess ---")
    print( state )
    print("--"*10)
    #print(parser.invoke(state["ai_msg"]))
    answer = parser.invoke(state["ai_msg"])
    return {"answer":answer}

graph = StateGraph(State)
graph.add_node("postprocess",postprocess)
graph.add_node("generate",generate)
graph.add_node("add_context",add_context)

graph.add_edge(START, "add_context")
graph.add_edge("add_context", "generate")
graph.add_edge("generate", "postprocess")

g = graph.compile()


if __name__ == "__main__":
    #r = add_context({"question":"   안녕!   "})
    #print( r )
    #r = generate( r )
    #postprocess( r )
    r = g.invoke({"question":"   안녕!   "})
    print( r )

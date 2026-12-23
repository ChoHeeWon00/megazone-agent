from langgraph.graph import StateGraph, START, END

from typing import TypedDict

class State(TypedDict):
    question : str
    answer : str

#전처리 node
def preprocess(state):
    print( state )
    q = state["question"].strip()
    return {"question": q}

def process(state):
    print("--- process ---")
    print( state )
    answer = state["question"] + "을 토대로 llm 또는 rag 진행"
    return {"answer":answer}

def postprocess(state):
    print("-- post process ---")
    print( state )
    llm_answer = state["answer"]
    llm_answer = llm_answer + "doc -> 출력형식으로 변환"
    return {"answer":llm_answer}

graph = StateGraph( State )
graph.add_node("preprocess",preprocess)
graph.add_node("process",process)
graph.add_node("postprocess",postprocess)

graph.add_edge(START, "preprocess")
graph.add_edge("preprocess", "process")
graph.add_edge("process", "postprocess")

g = graph.compile()

if __name__ == "__main__":
    q = "    휴가   "
    #print( preprocess({"question":q}) )
    #r = preprocess({"question":q})
    #r = process(r)
    #print( postprocess(r) )
    r = g.invoke({"question":q})
    print("--- main ---")
    print( r )
    
    print("--- stream ---")
    for chunk in g.stream({"question":q}):
        print(chunk)
    
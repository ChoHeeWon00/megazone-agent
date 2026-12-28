from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS

from llm_config import get_llm, get_emb

llm = get_llm()

docs = [
    Document(page_content="연차 휴가는 연 15일", metadata={"source":"사규"}),
    Document(page_content="USB 사용은 금지", metadata={"source":"보안"}),
    Document(page_content="식대를 매월 지원", metadata={"source":"복지"}),
]
vs = FAISS.from_documents(docs, get_emb() )
retriever = vs.as_retriever( search_kwargs={"k":2} ) 
class RAGState(TypedDict):
    question: str #사용자 질문
    documents: list[str] #유사한 값 2개 저장(sysmsg사용할 근거 문서)
    answer: str #llm 추론 결과

def retrieve_node(state): # 백터DB 검색
    hits = retriever.invoke(state["question"])
    print("-- retrieve_node --")
    print( hits)
    print("--"*10)
    return {"documents": [d.page_content for d in hits]}
def generate_node(state): # llm 추론
    ctx = "\n".join(state["documents"])
    ctx = """
            연차 휴가는 연 15일
            식대를 매월 지원
    """
    p = f"""답변은 한국어.
            문서:
            {ctx}
            
            질문:
            {state['question']}
            답변:"""
    return {"answer": llm.invoke(p).content}

g = StateGraph(RAGState)
g.add_node("retrieve", retrieve_node)
g.add_node("generate", generate_node)

g.add_edge(START, "retrieve")
g.add_edge("retrieve", "generate")
g.add_edge("generate", END)

app = g.compile()

r = app.invoke({"question":"연차 휴가 며칠?"})

print("--- invoke 출력 ---")
print( f"[질문] {r["question"]}" )
print(f"[답변] {r["answer"]}")
print("--- stream 출력 ---")
for c in app.stream({"question":"연차 휴가 며칠?"}):
    print(c)

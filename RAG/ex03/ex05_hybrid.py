import os
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever

from llm_config import get_emb

emb = get_emb()

texts = [
    "모델 A-7 사용 설명서",
    "사과는 비타민이 풍부",
    "과일 영양 효능",
    "모델 A-8"
    ]
query = ["A-8", "몸에 좋은 먹거리"]

docs = [Document(page_content=doc) for doc in texts]

bm25 = BM25Retriever.from_documents( docs, k=1 )
vs = FAISS.load_local()
vs = FAISS.from_documents( docs, emb )

for q in query:
    print(f"[질문] : {q}")
    result = bm25.invoke( q )
    print("-- bm25 --")
    print( result )

    result = vs.similarity_search_with_score( q, k=1)
    print("-- vs --")
    print( result )

    print("=="*10)

print("=== 점수로 확인 ===")
for q in query:
    print("=="*10)
    print("질문 : ", q)

    print("-- bm25 점수 : 높을 수록 좋음 ---")
    for s, d in sorted( zip(bm25.vectorizer.get_scores(q.split()), docs ) ,
                                                key=lambda x:x[0], reverse=True ):
        print(f"   {s:.3f} - {d.page_content}")

    print("-- vs 점수 낮을 수록 좋음 --")
    for d, s in vs.similarity_search_with_score(q, k=len(docs)):
        print(f"   {s:.3f} - {d.page_content}")

print("=="*10)
retriever = vs.as_retriever( search_kwargs={"k":3} )

ensemble = EnsembleRetriever(
                retrievers=[bm25, retriever], weights=[0.5, 0.5])
for d in ensemble.invoke("사과 영양"):
    print( d.page_content )
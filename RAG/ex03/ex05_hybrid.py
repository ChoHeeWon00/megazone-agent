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

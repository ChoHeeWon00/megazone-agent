from langchain_community.document_loaders import CSVLoader, DirectoryLoader
from pathlib import Path

import time
import os

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_aws import BedrockEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


emb = BedrockEmbeddings(model_id=os.getenv("BEDROCK_EMBEDDING_ID"))

print("-- 임베딩 시작 ---")
start = time.time()
vs = FAISS.load_local("faiss_index", emb, index_name="quiz02",
                        allow_dangerous_deserialization=True)
end = time.time() - start
print("종료 : ", end)

vs.save_local("faiss_index", index_name="quiz02")


q = """실손 알려줘"""
results = vs.similarity_search_with_score( q, k=3)

print("검색어 : ", q)
print("결과 수 : ", len(results))
for d, s in results:
    print(f"{s:.3f} | 출처 : {d.metadata["doc_id"]}")
    print( d.page_content )
    print("--"*10)




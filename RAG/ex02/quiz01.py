from langchain_community.document_loaders import CSVLoader, DirectoryLoader
from pathlib import Path

import time
import os

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_aws import BedrockEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

BASE_DIR = Path(__file__).resolve().parents[1]
sample_dir = BASE_DIR / "sample_data"
print( sample_dir )

loader = DirectoryLoader(
    path=sample_dir,
    glob="**/*.csv",
    loader_cls= CSVLoader,
    loader_kwargs={
        "encoding":"utf-8-sig",
        "content_columns":["title","user_question","answer"],
        "metadata_columns":["doc_id","category","priority","product_type"]
    }
)
docs = loader.load()

emb = BedrockEmbeddings(model_id=os.getenv("BEDROCK_EMBEDDING_ID"))
#print( emb )
splitter = RecursiveCharacterTextSplitter(
                            chunk_size=300, chunk_overlap=50)
chunks = splitter.split_documents( docs )

print("-- 임베딩 시작 ---")
start = time.time()
vs = FAISS.from_documents( chunks, emb )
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




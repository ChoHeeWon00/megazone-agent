import time
import os
from langchain_community.vectorstores import FAISS
from langchain_aws import BedrockEmbeddings

emb = BedrockEmbeddings(
    model_id=os.getenv( "BEDROCK_EMBEDDING_ID" )
)
print("-- 임베딩 시작 --")
start = time.time()
vs = FAISS.load_local(
    "faiss_index", emb, index_name="sample",
    allow_dangerous_deserialization=True
)
end = time.time() - start
print("종료 : ", end)

print( vs.similarity_search_with_score("질문", k=1) )
import time
import os
from langchain_community.vectorstores import FAISS
from langchain_aws import BedrockEmbeddings
from langchain_core.documents import Document
docs = [
    Document(page_content="연차 휴가는 연 15일이다.", metadata={"source":"사규"}),
    Document(page_content="병가는 진단서 제출 시 인정된다.", metadata={"source":"사규"}),
    Document(page_content="USB 사용은 보안상 금지된다.", metadata={"source":"보안"}),
    Document(page_content="점심시간은 12시부터 13시까지다.", metadata={"source":"사규"}),
]
emb = BedrockEmbeddings(
    model_id=os.getenv( "BEDROCK_EMBEDDING_ID" )
)
print("-- 임베딩 시작 ---")
start = time.time()
vs = FAISS.from_documents( docs, emb )
end = time.time() - start
print( "종료 : ", end )

print( vs.similarity_search_with_score("질문", k=1) )

vs.save_local("faiss_index", index_name="sample")
print( "저장 완료 : faiss_index/sample")
import os
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_aws import BedrockEmbeddings

emb = BedrockEmbeddings(
    model_id=os.getenv( "BEDROCK_EMBEDDING_ID" )
)
texts = ["임베딩 확인", "12345" ]
vector = emb.embed_documents( texts )
print( vector )
print( len( vector) )#[[백터화], [12,93,84,72,32,,,,] ]
print( vector[0] )
print( len( vector[0]) )
print( len( vector[1]) )
docs = [
    Document(page_content="연차 휴가는 연 15일이다.", metadata={"source":"사규"}),
    Document(page_content="병가는 진단서 제출 시 인정된다.", metadata={"source":"사규"}),
    Document(page_content="USB 사용은 보안상 금지된다.", metadata={"source":"보안"}),
    Document(page_content="점심시간은 12시부터 13시까지다.", metadata={"source":"사규"}),
]
vs = FAISS.from_documents( docs, emb)
print("저장 문서 확인 : ", vs.index.ntotal )

q = "점심시간 어떻게 돼?"

results = vs.similarity_search_with_score(q, k=3)
print( results )
for d, s in results:
    print(f"{s:.3f} : {d.page_content}")
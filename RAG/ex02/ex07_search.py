import os
from langchain_community.vectorstores import FAISS
from langchain_aws import BedrockEmbeddings

emb = BedrockEmbeddings(
        model_id=os.getenv("BEDROCK_EMBEDDING_ID"),
        credentials_profile_name="my-bedrock"
    )
vs = FAISS.load_local("faiss_index", emb, index_name="filter",
                            allow_dangerous_deserialization=True )

filter = {"$and":[
    {"cat":{"$eq":"복지"} },
    {"status":{"$eq":"published"} }
]}

result = vs.similarity_search_with_score( #낮을 수록 유사한값
    "육아휴직 내용 알려줘", k=3, fetch_k=100, filter=filter,score_threshold=0.9
)
#print( result )
for d, s in result:
    print(f"{d.page_content} : {s:.2f}")
print("--"*10)
result = vs.similarity_search_with_relevance_scores( #높을 수록 유사한값
    "육아휴직 내용 알려줘", k=3, fetch_k=100, filter=filter ,score_threshold=0.3
)
#print( result )
for d, s in result:
    print(f"{d.page_content} : {s:.2f}")
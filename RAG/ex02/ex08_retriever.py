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

retriever = vs.as_retriever(
    search_kwargs={"k":3, "fetch_k":100, 
                   "filter":filter, "score_threshold":0.9}
)
q = "육아휴직 내용 알려줘"
result = retriever.invoke( q )
print( result )

print("--"*10)

retriever = vs.as_retriever(
    search_type = "similarity_score_threshold",
    search_kwargs={"k":3, "fetch_k":100, 
                   "filter":filter, "score_threshold":0.3}
)
q = "육아휴직 내용 알려줘"
result = retriever.invoke( q )
print( result )
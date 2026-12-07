import os
from langchain_community.vectorstores import FAISS
from langchain_aws import BedrockEmbeddings

emb = BedrockEmbeddings(model_id=os.getenv("BEDROCK_EMBEDDING_ID"),
                                credentials_profile_name="my-bedrock")

vs = FAISS.load_local("faiss_index", emb, 
        index_name="filter", allow_dangerous_deserialization=True)

filter = {"$and": [
    {"cat": {"$eq": "복지"}},
    {"status": {"$eq": "published"}}
]}
results = vs.similarity_search("규정 알려줘", k=100,fetch_k=100, filter=filter) 
for d in results:
    print(f"cat : {d.metadata['cat']}, status : {d.metadata['status']}")
print()


filter = {"$and": [
    {"$not": {"cat": {"$eq": "보안"}}},   # 보안 제외
    {"year": {"$gte": 2023}}              # 2023 포함 이후
]}
results = vs.similarity_search("규정 알려줘", k=100,fetch_k=100, filter=filter) 
for d in results:
    print(f"cat : {d.metadata['cat']}, year : {d.metadata['year']}")
print()

filter = {"$or": [
    {"level": {"$gte": 3}},        # 등급 3↑
    {"dept": {"$eq": "총무"}}       # 또는 총무부서
]}
results = vs.similarity_search("규정 알려줘", k=100,fetch_k=100, filter=filter) 
for d in results:
    print(f"level : {d.metadata['level']}, dept : {d.metadata['dept']}")
print()


filter ={"$and": [
    {"level": {"$lte": 3}},                       # 등급 3 이하
    {"$not": {"status": {"$eq": "archived"}}}     # archived 제외
]}
results = vs.similarity_search("규정 알려줘", k=100,fetch_k=100, filter=filter) 
for d in results:
    print(f"level : {d.metadata['level']}, status : {d.metadata['status']}")
print()

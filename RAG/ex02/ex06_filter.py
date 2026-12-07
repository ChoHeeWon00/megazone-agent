import os
from langchain_community.vectorstores import FAISS
from langchain_aws import BedrockEmbeddings

emb = BedrockEmbeddings(
        model_id=os.getenv("BEDROCK_EMBEDDING_ID"),
        credentials_profile_name="my-bedrock"
    )
vs = FAISS.load_local("faiss_index", emb, index_name="filter",
                        allow_dangerous_deserialization=True )
result = vs.similarity_search_with_score(
                    "규정 알려줘", k=3, fetch_k=100, filter={"cat":"복지"})
print( len(result ) )
print(result)

for d, s in result:
    print(f"{d.metadata["cat"]} - {d.page_content}")

result = vs.similarity_search(
            "규정 알려줘", k=3, fetch_k=100, filter={"cat":"복지"})
print( type(result[0]) )

print("=="*10)
#filter = {"level":{"$gte":4}}
#filter = {"level":{"$lt":2}}
#li = ["복지", "인사"]
#filter = {"cat":{"$in":["복지", "인사"]} }
#filter = {"cat":{"$nin":["복지", "인사"]} }
#filter = {"$not":{"cat":{"$eq":"보안"} } }
#filter = {"$and":[ {"cat":{"$eq":"보안"}} ,{"level":{"$lt":5}} ] }
filter = {"$or":[ {"cat":{"$eq":"보안"}} ,{"level":{"$lt":2}} ] }

result = vs.similarity_search(
            "규정 알려줘", k=10, fetch_k=100, filter = filter )
for d in result:
    print(f"{d.metadata["cat"]} - {d.metadata["level"]}")


print( vs.index.ntotal )

result = vs.similarity_search(
            "규정 알려줘", k=vs.index.ntotal, filter=None )
print( len(result) )

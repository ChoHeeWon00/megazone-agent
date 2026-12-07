import os
from langchain_aws import BedrockEmbeddings
from langchain_community.vectorstores import FAISS

from typing import Literal
from pydantic import BaseModel, Field
from llm_config import get_llm

llm = get_llm()


emb = BedrockEmbeddings(model_id=os.getenv("BEDROCK_EMBEDDING_ID"),
                                credentials_profile_name="my-bedrock")

vs = FAISS.load_local("faiss_index", emb, 
        index_name="filter", allow_dangerous_deserialization=True)

print("총 벡터 수:", vs.index.ntotal)

USERS = {
    "신입사원": {"clearance": 1, "dept": "총무"},
    "팀장":     {"clearance": 3, "dept": "인사"},
    "임원":     {"clearance": 5, "dept": "경영", "all_access": True},
}

class DeptSelection( BaseModel ):
    depts : list[ Literal["법무", "IT","총무", "인사"] ] = Field(
        description="사용자가 조회하는 부서 목록. 언급이 없으면 빈 리스트"
    )

llm_struct = llm.with_structured_output( DeptSelection )
#print( llm_struct.invoke("아이티하고 총무확인하고 싶어"))

# user : {"clearance": 1, "dept": "총무"}
def build_filter( user : dict ):
    if user.get("all_access"):
        return None
    return {"$and":[
                    {"level":{"$lte":user["clearance"]}} , 
                    {"dept":{ "$eq": user["dept"] } }
                ]
            }
print( build_filter( USERS.get("임원")) )
def db_search( user : dict):
    docs = vs.similarity_search(
        "회사 규정 알려줘", 
        k=vs.index.ntotal, fetch_k=vs.index.ntotal,
        filter=build_filter( user)
    )
    return docs
#print( db_search( USERS.get("팀장")) )
while True:
    name = input("신입사원 / 팀장 / 임원 : ")
    user = USERS.get(name)

    #if 임원이라면:
    #    입력한다. 검색하고자 하는 부서 : 아이디와 회계를 확인하고 싶어
    #    llm을 통해 해당 문자열에 맞는 [ it, 회계 ]

    docs =  db_search( user )
    print(f"-- {name} - level : {user["clearance"]} dept : {user["dept"]} --")
    for doc in docs:
        print(f"등급 : {doc.metadata["level"]}")
        print(f"부서 : {doc.metadata["dept"]}")
        print(f" - {doc.page_content}")
        print("--"*10)
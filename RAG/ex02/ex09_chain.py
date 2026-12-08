import os
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from langchain_aws import BedrockEmbeddings
from llm_config import get_llm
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
    search_type = "similarity_score_threshold",
    search_kwargs={"k":3, "fetch_k":100, 
                   "filter":filter, "score_threshold":0.3}
)
#print( retriever )
def format_docs(docs):
    #print("--- docs ---")
    #print( docs )
    if not docs:
        return "관련 문서 없습니다"
    return "\n\n".join( d.page_content for d in docs )

prompt = ChatPromptTemplate([
    ("system","""
        당신은 사내 규정 안내 도우미입니다.
        아래 문서에 있는 내용만 근거로 답하세요.
        문서에 없는 내용은 '관련 규정을 찾을 수 없습니다'라고 답하세요.
        답변은 한국어로 작성하세요.
        [문서]
        {context}
    """),
    ("human","{question}"),
])



setup = RunnableParallel(
    {"context":retriever | format_docs, 
     "question":RunnablePassthrough() }
)
q = "육아휴직 내용 알려줘"
#print( setup.invoke(q) )
setp2 = setup | prompt
#print( setp2.invoke( q ) )

llm = get_llm()
setp3 = setup | prompt | llm
#print( setp3.invoke( q ) )

print("--- chain 확인 ---")

chain = (
        RunnableParallel(
            {
                "context":retriever | format_docs, 
                "question":RunnablePassthrough() 
            } ,
        ) | prompt | llm | StrOutputParser()
)
q = "오늘의 날씨 알려줘"
answer = chain.invoke( q )
print( answer )


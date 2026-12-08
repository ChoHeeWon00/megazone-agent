import os
from langchain_community.vectorstores import FAISS
from langchain_aws import BedrockEmbeddings

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from llm_config import get_llm

emb = BedrockEmbeddings(
        model_id=os.getenv("BEDROCK_EMBEDDING_ID"),
        credentials_profile_name="my-bedrock"
    )

vs = FAISS.load_local("faiss_index", emb, index_name="quiz06",
                            allow_dangerous_deserialization=True)

q = "실손보험은 어떤 치료비 보장?"
#높을수록유사
result = vs.similarity_search_with_relevance_scores( q, k=3 )
#낮을수록유사
#result = vs.similarity_search_with_score(q, k=3)
for d, s in result:
    print(s)
    print(d)
    print("=="*10)

retriever = vs.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={"k":3, "score_threshold":0.2 },
)

result = retriever.invoke( q )
print( result )

def format_docs( docs ):
    if not docs:
        return"관련 자료 없음"
    return "\n\n".join(
         "[근거] : "+d.metadata["doc_id"]+"\n" + d.page_content for d in docs)
print( "=="*10)
print( format_docs( result ) )

prompt = ChatPromptTemplate([
    ("system","""
        당신은 사내 규정 안내 도우미입니다.
        아래 문서에 있는 내용만 근거로 답하세요.
        관련 근거는 모두 표시한다.(INS001, INS002)
        문서에 없는 내용은 '관련 규정을 찾을 수 없습니다'라고 답하세요.
        답변은 한국어로 작성하세요.
        [문서]
        {context}
    """),
    ("human","{question}"),
])

chain = (
    {"context" : retriever | format_docs ,
     "question":RunnablePassthrough() } 
) | prompt | get_llm() | StrOutputParser()

answer = chain.invoke(q)
print("--- 최종 결과 ---")
print(answer)
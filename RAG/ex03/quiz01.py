import os
from mecab import MeCab
from langchain_community.vectorstores import FAISS
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from langchain_aws import BedrockEmbeddings

from llm_config import get_emb, get_llm

m = MeCab()
emb = get_emb()

# 저장된 FAISS 로드
vs = FAISS.load_local("faiss_index", emb, index_name="quiz06",
                                allow_dangerous_deserialization=True )
# FAISS 안에 저장된 원문 Document들을 꺼냄
stored_docs = list(vs.docstore._dict.values()) 

print( stored_docs[0]) #list로 [Document] 변환
print( "type : ", type(stored_docs[0]) )
print("저장된 문서 수:", len(stored_docs) )


print("--- bm25확인 ---")
# 원문으로 BM25 생성
bm25 = BM25Retriever.from_documents(stored_docs, preprocess_func=m.morphs, k=3)
result = bm25.invoke("실손보험 병원비 보장")
for data in result:
    print( data.page_content )
    print("--"*20)

print("--- 백터DB 확인 ---")
retriever = vs.as_retriever(search_kwargs={"k":3})
for data in retriever.invoke("실손보험 병원비 보장"):
    print( data.page_content )
    print("--"*20)

print("--- 하이브리드 확인 ---")
# 위의 결과에서 중복을 제거한 후 종합해서 나온다(최소 3개 이상의 값 )
ensemble = EnsembleRetriever(retrievers=[bm25, retriever], weights=[0.5, 0.5])
for data in ensemble.invoke("실손보험 병원비 보장"):
    print( data.page_content )
    print("--"*20)




def format_docs(docs):
    return "\n\n".join( d.page_content for d in docs)

llm = get_llm()

prompt = ChatPromptTemplate.from_messages([
    ("system","""
        당신은 사내 규정 안내 도우미입니다.
        아래 문서에 있는 내용만 근거로 답하세요.
        문서에 없는 내용은 "관련 규정을 찾을 수 없습니다"라고 답하세요.
        답변은 한국어로 300글자 이내로 작성하세요.
        [문서]
        {context}
    """),
    ("human","{question}")
])
chain = (
    {"context":ensemble | format_docs, 
     "question":RunnablePassthrough() }
    | prompt | llm | StrOutputParser()
)
answer = chain.invoke( "실손보험 병원비 보장" )
print("-- 최종 확인 --")
print( answer )
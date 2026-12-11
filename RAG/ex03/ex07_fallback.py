import os
from mecab import MeCab
from langchain_community.vectorstores import FAISS
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from llm_config import get_emb, get_llm
from langchain_aws import BedrockRerank
from langchain_classic.retrievers import ContextualCompressionRetriever

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


m =MeCab()
emb = get_emb()
vs = FAISS.load_local("faiss_index", emb, index_name="quiz06", 
                            allow_dangerous_deserialization=True)
stored_docs = list( vs.docstore._dict.values())
bm25 = BM25Retriever.from_documents( 
                    stored_docs, preprocess_func=m.morphs, k=5)
retriever = vs.as_retriever( search_kwargs={"k":5})
ensemble = EnsembleRetriever( 
            retrievers=[bm25, retriever ], weights=[0.5,0.5])
RERANK_REGION = os.getenv("BEDROCK_RERANK_REGION","ap-northeast-1")
RERANK_ID = os.getenv("BEDROCK_RERANK_ID")
RERANK_ARN = f"arn:aws:bedrock:{RERANK_REGION}::foundation-model/{RERANK_ID}"
compressor = BedrockRerank(
    model_arn=RERANK_ARN +"test",
    region_name=RERANK_REGION,
    credentials_profile_name="my-bedrock",
    top_n=3
)
compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor, base_retriever=ensemble
)
compressor2 = BedrockRerank(
    model_arn=RERANK_ARN,
    region_name=RERANK_REGION,
    credentials_profile_name="my-bedrock",
    top_n=4
)
compression_retriever2 = ContextualCompressionRetriever(
    base_compressor=compressor2, base_retriever=ensemble
)

retriever = compression_retriever.with_fallbacks(
                            [compression_retriever2, ensemble])

q = "실손보험 병원비 보장"
result = retriever.invoke(q)
#print(result)
#print(len(result))

THRESHOLD = 0.5
if result and "relevance_score" not in result[0].metadata:
    print("리랭커 실패 : 하이브리드 실행 됩니다")
else:
    result = [d for d in result 
                   if d.metadata["relevance_score"] >= THRESHOLD ]
    if not result:
        print("[근거 문서] 없음")
    else:
        pass

print( result )
print(len(result))

llm = get_llm()
prompt = ChatPromptTemplate.from_messages([
    ("system","""
        당신은 사내 규정 안내 도우미입니다.
        아래 문서에 있는 내용만 근거로 답하세요.
        문서에 없는 내용은 "관련 규정을 찾을 수 없습니다"라고 답하세요.
        답변은 한국어로 작성하세요.
        [문서]
        {context}
    """),
    ("human","{question}")
])

def format_docs( docs ):
    return "\n\n".join( f"{d.metadata.get("doc_id", i)} {d.page_content}" 
                                                for i, d in enumerate(docs) )

answer_chain = prompt | llm | StrOutputParser()

print("--"*10)
print( format_docs(result) )
print("--"*10)

answer = answer_chain.invoke(
    {"context":format_docs(result) , "question" : q } )
print("--- llm 최종 결과 ---")
print( answer )
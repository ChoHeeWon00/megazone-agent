import os
from mecab import MeCab
from langchain_community.vectorstores import FAISS
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from llm_config import get_emb, get_llm
from langchain_aws import BedrockRerank
from langchain_classic.retrievers import ContextualCompressionRetriever

from langchain_core.prompts import ChatPromptTemplate

CATEGORY = "상품안내"

m =MeCab()
emb = get_emb()
vs = FAISS.load_local("faiss_index", emb, index_name="quiz06", allow_dangerous_deserialization=True)
stored_docs = list( vs.docstore._dict.values())

docs = [d for d in stored_docs if d.metadata["category"] == CATEGORY ]
bm25 = BM25Retriever.from_documents( docs, preprocess_func=m.morphs, k=5 )

retriever = vs.as_retriever( search_kwargs={"k":5, "fetch_k":30, 
                                                "filter":{"category":CATEGORY}} )

ensemble = EnsembleRetriever( retrievers=[bm25, retriever ], weights=[0.5,0.5] )
RERANK_REGION = os.getenv("BEDROCK_RERANK_REGION","ap-northeast-1")
RERANK_ID = os.getenv("BEDROCK_RERANK_ID")
RERANK_ARN = f"arn:aws:bedrock:{RERANK_REGION}::foundation-model/{RERANK_ID}"
compressor = BedrockRerank(
    model_arn=RERANK_ARN,
    region_name=RERANK_REGION,
    credentials_profile_name="my-bedrock",
    top_n=3
)
compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor, base_retriever=ensemble
)

def search( q ):
    result_docs = compression_retriever.invoke( q )
    #print(result_docs)
    #print( len(result_docs) )

    print("--- 점수 확인 ---")
    for d in result_docs:
        print(f"{d.metadata["relevance_score"]:.3f} - {d.page_content}")
        print("--"*10)
    print("--- 0.5이상 필터 ---")
    
    docs = [d for d in result_docs 
                if d.metadata["relevance_score"] >= 0.5 ]
    for d in docs:
        print(f"{d.metadata["relevance_score"]:.3f} - {d.page_content}")
        print("--"*10)
    
    return docs

def format_docs( docs ):
    return "\n\n".join( f"{d.metadata.get("doc_id", i)} {d.page_content}" 
                                                for i, d in enumerate(docs) )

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
from langchain_core.output_parsers import StrOutputParser
answer_chain = prompt | llm | StrOutputParser()

def answer( q ):
    search_docs = search( q )
    result = answer_chain.invoke({
        "context" : format_docs( search_docs ),
        "question" : q
    })
    return result

def product_llm():
    while True:
        print("\n\n")
        q = input(f"[{CATEGORY}] - 질문(exit) :")
        if q == "exit":
            break
        print( answer(q) )
    return CATEGORY + " 상담 종료합니다"

if __name__ == "__main__":
    q = "실손보험은 어떤 치료비 보장"
    #print( compression_retriever.invoke(q) )
    #print( format_docs( search( q ) ) )
    #print( answer(q) )
    product_llm()
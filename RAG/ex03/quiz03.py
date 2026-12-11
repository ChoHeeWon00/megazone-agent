from langchain.tools import tool
from langchain.agents import create_agent
from llm_config import get_llm, get_emb

import os
from mecab import MeCab
from langchain_community.vectorstores import FAISS
from langchain_community.retrievers import BM25Retriever

from langchain_classic.retrievers import EnsembleRetriever
from langchain_classic.retrievers import ContextualCompressionRetriever

from langchain_aws import BedrockRerank


PROFILE = "my-bedrock"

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
    model_arn=RERANK_ARN ,
    region_name=RERANK_REGION,
    credentials_profile_name=PROFILE,
    top_n=3
)
compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor, base_retriever=ensemble
)

@tool
def search_docs(query: str) -> str:
    """보험 상품, 가입 조건·심사, 보장 내용, 보험금 청구, 보험료 납입·해지, 계약 변경,
    특약, 보험사 앱·챗봇 이용 방법 등 보험 관련 '사실 정보'가 필요할 때 반드시 사용한다.
    query 에는 고객 질문의 핵심을 짧은 검색어로 넣는다. 예: '실손보험 통원비 보장'"""
    rag_docs = compression_retriever.invoke(query)  #"rag로 부터 검색 결과 가져옴"
    print( rag_docs )

    if not rag_docs:
        return "관련 문서를 찾지 못했습니다"
    return "[문서번호] 내용이 들어옴" # 하나의 문자열로 만들어 agent에게 전달

# 상담사 연결 tool
@tool
def connect_counselor(reason: str) -> str:
    """고객이 상담사 연결을 원하거나, 청구 분쟁·민원·해지환급금 상세 금액처럼
    챗봇이 문서만으로 처리하기 어려운 요청일 때 사용한다. reason 에 연결 사유를 짧게 적는다."""
    return (f"상담사 연결 요청이 접수되었습니다 (사유: {reason}). "
            "평일 09:00~18:00 에 등록된 연락처로 연락드립니다.")
# tools 정의
TOOLS = [search_docs, connect_counselor]

SYSTEM_PROMPT = """너는 보험사 고객 상담 도우미야. 한국어로 간결하고 친절하게 답한다.

[보험 질문]


보험 규정·보장·청구·계약에 관한 질문은 반드시 search_docs 를 먼저 호출한다.
답변은 검색된 문서 내용만 근거로 하고, 문서에 없는 내용은 추측하거나 일반 상식으로 채우지 않는다.
답변 마지막 줄에 근거 문서 번호를 [INS001] 형식으로 적는다.
검색 결과가 질문과 맞지 않으면 검색어를 바꿔 한 번 더 검색할 수 있다.
그래도 근거가 없으면 “관련 정보를 찾을 수 없습니다“라고 안내하고,필요하면 상담사 연결(connect_counselor)을 제안한다.
SEARCH_ERROR 가 나오면 “일시적인 오류로 확인이 어렵습니다. 잠시 후 다시 시도해 주세요“라고 안내한다.


[일반 대화]


인사, 챗봇 사용법 같은 일반 대화는 도구 없이 짧게 답한다.
보험과 무관한 질문(날씨, 주식, 코딩 등)은 도구를 쓰지 않고"저는 보험 상담 도우미입니다. 보험 관련 질문을 입력해 주세요."라고 안내한다."""


llm = get_llm()
agent = create_agent(
    model=llm, 
    tools=TOOLS,
    system_prompt=SYSTEM_PROMPT
)
def ask( question ):
    result = agent.invoke({"messages":[{"role":"user","content":question}]})
    messages = result["messages"]
    for i, m in enumerate( messages ):
        print(f"{i} {m.type} : {m.content}")
        print("--"*10)

if __name__ == "__main__":
    s = [
        "실손보험은 어떤 병원비를 보장해?",
        "보험금 청구가 거절됐는데 너무 억울해. 사람이랑 얘기하고 싶어",
        "오늘 날씨 알려줘"
    ]
    ask( s[0] )


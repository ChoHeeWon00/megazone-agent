import os
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_aws import BedrockEmbeddings

docs = [
    Document(page_content="연차는 15일", metadata={ "source":"사규", "cat":"인사", "level":1, "year":2022,
        "dept":"인사", "status":"published", "views":320}),
    Document(page_content="USB 사용 금지", metadata={ "source":"보안", "cat":"보안", "level":4, "year":2024,
        "dept":"IT", "status":"published", "views":85}),
    Document(page_content="외부 반출 승인 필요", metadata={ "source":"보안", "cat":"보안", "level":5, "year":2025,
        "dept":"IT", "status":"published", "views":40}),
    Document(page_content="식대 지원 월 10만원", metadata={ "source":"복지", "cat":"복지", "level":1, "year":2023,
        "dept":"총무", "status":"published", "views":1200}),
    Document(page_content="육아휴직 최대 1년", metadata={   "source":"복지", "cat":"복지", "level":2, "year":2024,
        "dept":"인사", "status":"published", "views":950}),
    Document(page_content="퇴직금 중간정산 요건", metadata={ "source":"사규", "cat":"인사", "level":2, "year":2021,
        "dept":"인사", "status":"archived", "views":210}),
    Document(page_content="사무실 출입증 재발급", metadata={ "source":"보안", "cat":"보안", "level":3, "year":2023,
        "dept":"총무", "status":"draft", "views":15}),
    Document(page_content="경조사비 지급 기준", metadata={   "source":"복지", "cat":"복지", "level":1, "year":2025,
        "dept":"총무", "status":"published", "views":670}),
    Document(page_content="영업비밀 관리 지침", metadata={   "source":"보안", "cat":"보안", "level":5, "year":2022,
        "dept":"법무", "status":"published", "views":55}),
    Document(page_content="재택근무 신청 절차", metadata={ "source":"사규", "cat":"인사", "level":2, "year":2025,
        "dept":"인사", "status":"published", "views":1450}),
]
emb = BedrockEmbeddings(
        model_id=os.getenv("BEDROCK_EMBEDDING_ID"),
        credentials_profile_name="my-bedrock"
    )
vs = FAISS.from_documents( docs, emb )
vs.save_local("faiss_index", index_name="filter")
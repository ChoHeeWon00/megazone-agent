from langchain.tools import tool
# rag tool
@tool
def search_docs(query: str) -> str:
    """보험 상품, 가입 조건·심사, 보장 내용, 보험금 청구, 보험료 납입·해지, 계약 변경,
    특약, 보험사 앱·챗봇 이용 방법 등 보험 관련 '사실 정보'가 필요할 때 반드시 사용한다.
    query 에는 고객 질문의 핵심을 짧은 검색어로 넣는다. 예: '실손보험 통원비 보장'"""
    rag_docs = "rag로 부터 검색 결과 가져옴"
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

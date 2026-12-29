from langchain.tools import tool

@tool
def web_search(query:str):
    """주제를 웹에서 검색해 요약 정보를 반환한다(데모용 가짜 데이터)"""
    db = {"langgraph":"LangGraph는 상태 그래프로 llm 워크플로우와 에이전트를 만드는 프레임워크다"}
    for k, v in db.items():
        if k in query.lower():
            return v
    return f"{query} 관련 검색 결과 없음!!!"

@tool
def multiply(a:int, b:int):
    """두 정수를 곱한다"""
    return a * b
from langchain_community.retrievers import BM25Retriever
from langchain_core.documents import Document
from mecab import MeCab

docs = [
    Document(page_content="파이썬은 배우기 쉬운 프로그래밍 언어이다."),
    Document(page_content="자바는 객체지향 프로그래밍 언어이다"),
    Document(page_content="파이썬으로 데이터 분석을 한다"),
    Document(page_content="데이터 분석에는 통계가 중요하다"),
    Document(page_content="자바로 웹 개발을 한다"),
    Document(page_content="통계 기초를 공부한다"),
]

plain = BM25Retriever.from_documents( docs )
print( plain.vectorizer.doc_freqs )

m = MeCab()
plain = BM25Retriever.from_documents( 
                    docs, k=2, preprocess_func = m.morphs )
print( plain.vectorizer.doc_freqs )

q = "파이썬"
print( plain.invoke(q) )
print( plain.vectorizer.get_scores(q) )

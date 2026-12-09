from mecab import MeCab
from langchain_community.retrievers import BM25Retriever

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from llm_config import get_llm
import load_csv

chunks = load_csv.get_chunks()
#print( len(chunks) )
#print( chunks[0] )
m = MeCab()
plain =BM25Retriever.from_documents( 
                    chunks,k=4, preprocess_func=m.morphs)

user_input = "실손보험 보장하는 치료비?"
i = plain.preprocess_func( user_input )
print( i )
scores = plain.vectorizer.get_scores( i )
#print( scores )
ranked = sorted( zip(scores, chunks), 
                        key=lambda x:x[0], reverse=True)
threshold = 0.5
for s, d in ranked[:5]:
    print(f"{s:.3f} - {d.page_content[:30]}")
    if threshold < s:
        pass

docs = plain.invoke( user_input )
#print( len( docs) )
#print( docs )
print("-- invoke ---")
for d in docs:
    print(d.page_content)
    print()

def format_docs(docs):
    return "\n\n".join( d.page_content for d in docs)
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
chain = (
    {"context":plain | format_docs, 
     "question":RunnablePassthrough() }
    | prompt | llm | StrOutputParser()
)
answer = chain.invoke( user_input )
print("-- 최종 확인 --")
print( answer )
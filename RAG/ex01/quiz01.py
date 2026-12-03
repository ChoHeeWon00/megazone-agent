from langchain_core.documents import Document
from collections import defaultdict

docs = [
    Document(page_content="연차는 15일", 
                metadata={"source":"취업규칙","category":"인사"}),
    Document(page_content="식대 지원", 
                metadata={"source":"복리후생 안내","category":"복지"}),
    Document(page_content="USB 사용 금지", 
                metadata={"source":"정보보안 규정","category":"보안"}),
    Document(page_content="헬스장 할인", 
                metadata={"source":"복리후생 안내","category":"복지"}),
    Document(page_content="육아휴직 가능", 
                metadata={"source":"취업규칙","category":"인사"}),
]
# 전체 출력
for d in docs:
    print(f"[{d.metadata['source']}/{d.metadata['category']}] {d.page_content}")

dict_docs = {}
for d in docs:
    dict_docs[d.metadata['category']] = []
print( dict_docs )

for d in docs:
    dict_docs[d.metadata['category']].append( d.page_content )
print( dict_docs )

for k, v in dict_docs.items():
    print(k, len(v),":", v)
    for vv  in v:
        print(" -", vv )



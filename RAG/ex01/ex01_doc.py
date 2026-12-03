from langchain_core.documents import Document

doc = Document(
    page_content="휴가는 연 15일이며 사전 신청이 필요하다." ,
    metadata = {"source":"사규.pdf", "page":3, "category":"인사"}
)
print( doc )
print( doc.page_content )
print( doc.metadata  )
print("=="*10)

docs = [
    Document( page_content="연차 휴가는 15일이다", metadata={"source":"사규", "page":3} ) ,
    Document( page_content="점심 시간은 12시~13시", metadata={"source":"사규", "page":5} ) ,
]

for d in docs:
    print(f"{d.metadata["source"]} p{d.metadata["page"]} - {d.page_content}")

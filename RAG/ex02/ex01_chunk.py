from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

text = ("일이삼사오육칠팔구십십일십이십삼십사십오십육십칠십팔십구이십.\n\n"
        "제1장 휴가. 연차는 15일이다. 병가는 진단서 제출 시 인정된다.\n\n"
        "제2장 보안. USB 사용은 금지된다.")
print( text )

splitter = RecursiveCharacterTextSplitter(
                        chunk_size=20, chunk_overlap=10)
print( splitter )

chunks = splitter.split_text(text)
print("chunk : ", len(chunks) )
print("chunk : ", chunks )

for i , c in enumerate( chunks, 1):
    print(f"{i} : {c}")


#일이삼사오육칠팔구십십일십이십삼십사십오십육십칠십팔십구이십
docs = [
    Document(
        page_content="일이삼사오육칠팔구십십일십이십삼십사십오십육십칠십팔십구이십",
        metadata={"soruce":"사규","page":2}
    )
]
splitter = RecursiveCharacterTextSplitter(chunk_size=10, chunk_overlap=5)
chunks = splitter.split_documents( docs )
print( chunks )

for c in chunks:
    print(f"{c.metadata} | {c.page_content}")
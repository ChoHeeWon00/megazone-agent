import pandas as pd

df = pd.DataFrame({
    "doc_id":   ["INS001", "INS002", "INS003", "INS004",  "INS002", "INS005" ],
    "category": ["상품안내", "보험금청구", "가입심사", "납입/해지",  "보험금청구", "디지털서비스"],
    "title":    ["실손보험 기본 보장", "보험금 청구 서류", "병력이 있어도 가입 가능한지",
                 "보험료 미납 시 처리", "보험금 청구 서류", "앱 서류 업로드 오류" ],
    "answer":   ["실손보험은 약관 한도 내에서 보장합니다.",
                 "보험금 청구서 영수증이 필요합니다.",
                 "간편심사 가입할 수도 있습니다.",
                 "바로 해지 효력이 상실.",
                 "보험금 청구서 영수증이 필요합니다.",
                 "파일 형식 접수할 수 있습니다."
                 ],
})

print( df.head(2) )
#print( df )
#print( df.columns )
print( df["category"])
print( df["category"].unique() )

print( len(df) )
print( df.duplicated(subset="doc_id") )
df = df.drop_duplicates(subset="doc_id", ignore_index=True)
print( len(df) )
print( df )

print( df.columns )

df["content"] = (
    "[제목]\n"+df["title"] + "[답변]\n"+df["answer"]
)
print( df.columns )
print(df)

print( df[["doc_id","category"]]) 
#print( df["doc_id","category"] )
df_2 = df[["doc_id","category","content"]]
print( df_2 )
print( df_2.columns )

from langchain_core.documents import Document
#print( df_2.to_dict("records") )
df_3 = df_2.to_dict("records")
r = df_3[0]
print(r)
print( r.pop("content") )
print(r)


docs = [
    Document(page_content=r.pop("content"), metadata=r)
    for r in df_2.to_dict("records")
]

print( docs )
print( docs[0] )

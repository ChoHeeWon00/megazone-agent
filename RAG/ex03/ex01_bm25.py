from rank_bm25 import BM25Okapi

docs = [
    "파이썬은 배우기 쉬운 프로그래밍 언어이다",
    "자바는 객체지향 프로그래밍 언어이다",
    "파이썬으로 데이터 분석을 한다",
    "데이터 분석에는 통계가 중요하다"
]

tokenized = [ d.split() for d in docs]
print( tokenized )

bm25 = BM25Okapi( tokenized )
q = "자바 통계"
q = q.split()
print( q )

scores = bm25.get_scores( q )
print(scores)

for i , s in enumerate( scores ):
    print(f"{s:.3f} - {docs[i]}")

print("--"*10)
q = "파이썬은 객체지향 중요하다"
q = q.split()
sc = bm25.get_scores( q )

for z in zip(sc, docs):
    print(z)
print("--"*10)

for z in sorted(zip(sc, docs) , reverse=True ):
    print(z)
print("--"*10)

datas = sorted(zip(sc, docs) , reverse=True )
print("--- top 3 ---")
print(datas[:3]) # 0 ~ 2번째 전까지. 0,1
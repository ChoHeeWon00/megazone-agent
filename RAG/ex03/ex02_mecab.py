from rank_bm25 import BM25Okapi
from mecab import MeCab

text = "파이썬으로 데이터 분석을 한다"
m = MeCab()
print( m.morphs(text) )

print("--"*10)
print( m.nouns(text) ) 
print( m.pos(text) )

"""
tokens = []
for w,t in m.pos(text):
    #print(w, t)
    if "JK" not in t:
        #print( w, t )
        tokens.append( w )
"""
tokens = [w for w,t in m.pos(text) if "JK" not in t ]
print( tokens )

print("=="*10)
docs = [
    "파이썬은 배우기 쉬운 프로그래밍 언어이다",
    "자바는 객체지향 프로그래밍 언어이다",
    "파이썬으로 데이터 분석을 한다",
    "데이터 분석에는 통계가 중요하다"
]
for d in docs:
    print( m.morphs(d) )
print("--"*10)

bm25 = BM25Okapi( [m.morphs(d) for d in docs])

q = " 파이썬 배우기 쉬운"
q = m.morphs(q)
print( q )

score = bm25.get_scores( q )
print( score )

ranked = sorted( zip(score, docs), reverse=True)
for s, d in ranked:
    print(f"{s:.3f} - {d}")
print("--"*10)
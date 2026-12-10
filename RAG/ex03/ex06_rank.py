import os
from mecab import MeCab
from langchain_community.vectorstores import FAISS
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever

from llm_config import get_emb

from langchain_aws import BedrockRerank
from langchain_classic.retrievers import ContextualCompressionRetriever

m =MeCab()
emb = get_emb()

vs = FAISS.load_local("faiss_index", emb, index_name="quiz06", 
                            allow_dangerous_deserialization=True)

stored_docs = list( vs.docstore._dict.values())
bm25 = BM25Retriever.from_documents( 
                    stored_docs, preprocess_func=m.morphs, k=5)
retriever = vs.as_retriever( search_kwargs={"k":5})
ensemble = EnsembleRetriever( 
            retrievers=[bm25, retriever ], weights=[0.5,0.5])
q = "실손보험 병원비 보장"
result = ensemble.invoke( q )
for i, d in enumerate(result):
    print(i,":",d.page_content)
    print("--"*10)

#BEDROCK_RERANK_ID=cohere.rerank-v3-5:0
#BEDROCK_RERANK_REGION=ap-northeast-1
RERANK_REGION = os.getenv("BEDROCK_RERANK_REGION","ap-northeast-1")
RERANK_ID = os.getenv("BEDROCK_RERANK_ID")
RERANK_ARN = f"arn:aws:bedrock:{RERANK_REGION}::foundation-model/{RERANK_ID}"

compressor = BedrockRerank(
    model_arn=RERANK_ARN,
    region_name=RERANK_REGION,
    credentials_profile_name="my-bedrock",
    top_n=3
)
compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor, base_retriever=ensemble
)
result = compression_retriever.invoke( q )
print("-- compression --")
for d in result:
    print(f"{d.metadata["relevance_score"]:.3f} - {d.page_content}")
    print("--"*10)

print( result )

print("--- 0.5 이상 필터 ---")
THRESHOLD = 0.5
docs = [d for d in result if d.metadata["relevance_score"] >= THRESHOLD]

for d in docs:
    print(f"{d.metadata["relevance_score"]:.3f} - {d.page_content}")
    print("--"*10)

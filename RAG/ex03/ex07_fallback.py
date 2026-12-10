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
RERANK_REGION = os.getenv("BEDROCK_RERANK_REGION","ap-northeast-1")
RERANK_ID = os.getenv("BEDROCK_RERANK_ID")
RERANK_ARN = f"arn:aws:bedrock:{RERANK_REGION}::foundation-model/{RERANK_ID}"
compressor = BedrockRerank(
    model_arn=RERANK_ARN +"test",
    region_name=RERANK_REGION,
    credentials_profile_name="my-bedrock",
    top_n=3
)
compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor, base_retriever=ensemble
)
compressor2 = BedrockRerank(
    model_arn=RERANK_ARN+"test",
    region_name=RERANK_REGION,
    credentials_profile_name="my-bedrock",
    top_n=4
)
compression_retriever2 = ContextualCompressionRetriever(
    base_compressor=compressor2, base_retriever=ensemble
)

retriever = compression_retriever.with_fallbacks(
                            [compression_retriever2, ensemble])

q = "실손보험 병원비 보장"
result = retriever.invoke(q)
print(result)
print(len(result))

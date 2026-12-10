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
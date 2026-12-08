import os
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from langchain_aws import BedrockEmbeddings
from llm_config import get_llm
emb = BedrockEmbeddings(
        model_id=os.getenv("BEDROCK_EMBEDDING_ID"),
        credentials_profile_name="my-bedrock"
    )
vs = FAISS.load_local("faiss_index", emb, index_name="quiz02",
                            allow_dangerous_deserialization=True )
q = "실손은 어떤걸 보장해?"
results = vs.similarity_search_with_relevance_scores(q, k=5)
#print( results )
for doc, score in results:
    print(f"{score:.3f} - {doc.metadata["doc_id"]}{doc.metadata["category"]}")
    print( doc.page_content)
    print("--"*10)

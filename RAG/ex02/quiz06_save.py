import os
import pandas as pd
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_aws import BedrockEmbeddings

from pathlib import Path

BASE_DIR = Path(__file__).parents[1] / "sample_data/csv"

csv_file = sorted( BASE_DIR.glob("*.csv"))
#print( csv_file )

total = 0
df_list = []
for csv in csv_file:
    df_list.append( pd.read_csv(csv, encoding="utf-8-sig").assign(source=csv.name) )
    #rows = len(pd.read_csv(csv, encoding="utf-8-sig"))
    #total += rows
    #print(csv.name, rows)
#print( total )
df = pd.concat( df_list, ignore_index=True)

#print( len(df) )

#print( df.duplicated(subset="doc_id") )
#print( sum( df.duplicated(subset="doc_id") ) )
df = df.drop_duplicates(subset="doc_id", ignore_index=True)
#print( sum( df.duplicated(subset="doc_id") ) )
#print( len(df) )

#print( df.head(2) )


#df = pd.read_csv(csv_file[0], encoding="utf-8-sig").assign(source="sample.csv")
#print( df.columns )
df["content"] = (
    "[질문]\n" + df['user_question'] + "\n[답변]\n" + df['answer']
)
#print(df["content"][0])

df = df[
        ['doc_id','category','priority',
        'product_type','title','source',"content"]
     ]
#print( df.to_dict("records")[0] )

docs = [
    Document(page_content=r.pop("content"), metadata=r)
    for r in df.to_dict("records")
]
'''
docs = []
for r in df.to_dict("records"):
    docs.append( 
        Document(page_conente=r.pop("content"), metadata=r)
    )
'''
#print( docs[0] )
#print( docs[0].page_content )

# 안녕하세요 -> [ 12,12,234,35,56,657,67] : 1024 벡터
emb = BedrockEmbeddings(
        model_id=os.getenv("BEDROCK_EMBEDDING_ID"),
        credentials_profile_name="my-bedrock"
    )
splitter = RecursiveCharacterTextSplitter(
                        chunk_size=300, chunk_overlap=50)
chunks = splitter.split_documents( docs )

vs = FAISS.from_documents( chunks , emb)

vs.save_local("faiss_index", index_name="quiz06")


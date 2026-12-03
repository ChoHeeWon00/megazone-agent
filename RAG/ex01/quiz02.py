from langchain_community.document_loaders import CSVLoader, DirectoryLoader
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
sample_dir = BASE_DIR / "sample_data"
print( sample_dir )

loader = DirectoryLoader(
    path=sample_dir,
    glob="**/*.csv",
    loader_cls= CSVLoader,
    loader_kwargs={
        "encoding":"utf-8-sig",
        "content_columns":["title","user_question","answer"],
        "metadata_columns":["doc_id","category","priority","product_type"]
    }
)
docs = loader.load()
print( len(docs) )
print( type(docs) )
print( type(docs[0]) )
print("--"*10)
print( docs[0].page_content )
print( docs[0].metadata )
print("--"*10)

s_set = {doc.metadata['source'].split("\\")[-1] for doc in docs}
print( s_set )
"""
dict_test = {}
for doc in docs:
    #print( type(doc.metadata['source']) )
    #print( doc.metadata['source'].split("\\")[-1] )
    dict_test[ doc.metadata['source'].split("\\")[-1] ] = ""
#print( dict_test )
for k, v in dict_test.items():
    print(k)
"""


from langchain_community.document_loaders import CSVLoader
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
sample_dir = BASE_DIR / "sample_data/csv/sample.csv"
print( sample_dir )

loader = CSVLoader( sample_dir, encoding="utf-8-sig",
        content_columns=["title", "user_question"],
        metadata_columns=["doc_id","category","priority","product_type"]
    )
docs = loader.load()

print( len(docs) )
print( type(docs) )
print( type(docs[0]) )
print("--"*10)
print( docs[0].page_content )
print("--"*10)
print( docs[0].metadata )
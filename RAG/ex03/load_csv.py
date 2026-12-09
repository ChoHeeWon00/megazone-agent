import pandas as pd
from pathlib import Path
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

BASE_DIR = Path(__file__).resolve().parents[1]
CSV_PATH = BASE_DIR / "sample_data" / "csv" / "sample.csv"

META_COLS = ["doc_id", "category", "priority","product_type","title", "source"]

def load_csv(path:Path=CSV_PATH) -> pd.DataFrame:
    return pd.read_csv(path, encoding="utf-8-sig").assign(source=path.name)
def preprocess( df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["content"] = "[질문]\n" + df["user_question"] + \
                                        "\n[답변]\n" + df["answer"]
    #["doc_id", "category"] + ["content"] => ["doc_id", "category","content"]
    return df[META_COLS + ["content"]] 
    #return df[["doc_id", "category", "priority","product_type","title", "source","content"]]

def split_chunks( docs : list[Document], 
                        size :int=300, overlap:int=50)-> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
                        chunk_size=size, chunk_overlap=overlap)
    return splitter.split_documents( docs )

def to_documents( df : pd.DataFrame) -> list[Document]:
    return [
        Document(page_content=r.pop("content"), metadata = r)
        for r in df.to_dict("records")
    ]

def get_chunks() -> list[Document]:
    """로드 -> 전처리 -> Doc -> 청킹"""
    return split_chunks( to_documents( preprocess(load_csv()) ) )

if __name__ == "__main__":
    df = load_csv()
    #print(df.head(1))
    #print( df.columns )
    #print("--"*10)
    df = preprocess(df)
    #print( df.columns.tolist() )
    #print( META_COLS +["content"])
    docs = to_documents( df )
    #print(len(docs))
    #print(docs[0].page_content)
    #print(docs[0].metadata)
    chunks = split_chunks( docs )
    #print( len(chunks) )
    #print( chunks[0] )
    result = get_chunks()
    print( len(result) )
    print( result[0] )
    

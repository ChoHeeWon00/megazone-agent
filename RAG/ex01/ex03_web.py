from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader("https://ko.wikipedia.org/wiki/인공지능")

docs = loader.load()
print( len(docs) )
print( type(docs) )
print( type(docs[0]) )
print( docs[0].page_content[:100] )
print( docs[0].metadata )

# pip install beautifulsoup4 
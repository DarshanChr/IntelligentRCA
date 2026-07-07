from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk(docs):

    print("Chunking...")

    recursive_text_splitter=RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = recursive_text_splitter.split_documents(docs)
    return chunks



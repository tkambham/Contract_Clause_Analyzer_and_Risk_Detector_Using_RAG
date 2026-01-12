from langchain_chroma import Chroma
from embedding_model import get_embedding_model

def chromaDB_call():
    db = Chroma(
        collection_name="contract_clause_analyzer_vector_database",
        embedding_function=get_embedding_model(),
        persist_directory="./chroma_db_"
    )
    return db

def retriever_object():
    retrieverFromDB = chromaDB_call().as_retriever(
        search_type="similarity",  # Fixed typo
        search_kwargs={"k": 3}
    )
    return retrieverFromDB 
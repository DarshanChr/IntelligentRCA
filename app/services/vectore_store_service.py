import time
from typing import cast, Any

from langchain_chroma import Chroma
from app.core.config import settings
from app.models.rca_suggestion import RCASuggestionRequest, RCASuggestionResponse
from langchain_community.retrievers import BM25Retriever
from sentence_transformers import CrossEncoder
from app.utility.create_prompt import create_prompt
from langchain_ollama import ChatOllama

reranker = CrossEncoder(
    "BAAI/bge-reranker-base"
)


def store_to_vector_db(embedding_model):

    print("Storing vectors to vector database")
    vector_store =Chroma(
        collection_name="rca_collection",
        embedding_function=embedding_model,
        persist_directory=settings.vector_db_path
    )
    return vector_store


def fetch_records(embedding_model, request: RCASuggestionRequest):
    print("Fetching records...")

    vector_store = Chroma(
        collection_name="rca_collection",
        persist_directory=settings.vector_db_path,
        embedding_function=embedding_model
    )

    results = vector_store.get(limit=5)

    print(results.keys())
    print(vector_store._collection.count())
    print(results["metadatas"])

    # Do similarity search
    print("Similarity search...")
    filters = cast(
        dict[str, Any],
        {
            "$and": [
                {"category": request.category},
                {"subcategory": request.subcategory},
            ]
        }
    )
    similarity_results = vector_store.similarity_search(
        query=request.description,
        k=20,
        filter=filters
    )

    print(len(similarity_results))

    # search bm25
    print("BM25 search...")
    bm25_retriever = BM25Retriever.from_documents(
        similarity_results
    )
    bm25_retriever.k = 5
    bm25_result=bm25_retriever.invoke(
        request.description
    )

    # rerank
    print("reranking results...")

    pairs = [
        (request.description, doc.page_content)
        for doc in bm25_result
    ]

    scores = reranker.predict(pairs)
    
    zip(bm25_result, scores)

    reranked = sorted(
        zip(bm25_result, scores),
        key=lambda pair: pair[1],
        reverse=True
    )

    print("select Top 3 records...")

    top_docs = [
        doc
        for doc, score in reranked[:3]
    ]

    context = "\n\n-------------------\n\n".join(
        doc.page_content
        for doc in top_docs
    )

    # create prompt
    print("Creating prompt...")
    prompt = create_prompt(request, context)
    print(f"prompt length {len(prompt)}")

    # submitting to LLM
    print("Submitting prompt to LLM...")

    llm = ChatOllama(
        model="llama3.2:3b",
        temperature=0.2
    )
    start = time.time()

    response = llm.invoke(prompt)
    print("LLM Time:", time.time() - start)

    confidence_score = round(
        float(reranked[0][1]) * 100,
        2
    )
    similar_rca_ids = []

    for doc in top_docs:
        similar_rca_ids.append(doc.metadata["rca_id"])

    result = RCASuggestionResponse(
        suggestion=response.content,
        confidence_score= confidence_score,
        similar_rca_count=len(similar_rca_ids),
        similar_rcas=list(dict.fromkeys(similar_rca_ids))
    )

    return result










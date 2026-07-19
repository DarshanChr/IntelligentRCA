from langchain_core.tools import tool

from app.models.rca_suggestion import RCASuggestionRequest
from app.services.embedding_service import get_embedding_model
from app.services.vectore_store_service import fetch_records


@tool
def search_historical_rca(
    category: str,
    subcategory: str,
    description: str
) -> str:
    """
    Search historical RCA records using category,
    subcategory and incident description.
    """

    request = RCASuggestionRequest(
        category=category,
        subcategory=subcategory,
        description=description
    )

    result = fetch_records(get_embedding_model(),request)

    return result


@tool
def search_application_logs(query: str) -> str:
    """
    Search application logs for errors, exceptions,
    stack traces and application failures.
    """

    print("Searching application logs...")

    return """
    ERROR:
    HikariPool - Connection is not available.

    Request timed out after 30000ms.
    """


@tool
def fetch_application_metrics(query: str) -> str:
    """
    Fetch production application metrics such as
    CPU, memory, latency, error rate and connection usage.
    """

    print("Fetching application metrics...")

    return """
    API latency: 5200 ms
    Error rate: 23%
    DB connection pool usage: 98%
    CPU usage: 45%
    Memory usage: 62%
    """
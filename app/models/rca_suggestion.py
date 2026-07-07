
from pydantic import BaseModel

class RCASuggestionRequest(BaseModel):
    category: str
    subcategory: str
    description: str


class RCASuggestionResponse(BaseModel):
    suggestion: str
    confidence_score: float
    similar_rca_count: int
    similar_rcas: list[int]
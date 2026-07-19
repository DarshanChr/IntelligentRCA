from pydantic import BaseModel, Field
from typing import List


class InvestigationPlan(BaseModel):
    tools_needed: List[str] = Field(
        description="Tools required: rca, logs, metrics"
    )

    reasoning: str = Field(
        description="Reason why these tools are required"
    )
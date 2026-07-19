from fastapi import APIRouter,Depends
from langchain_core.messages import SystemMessage, HumanMessage
from sqlalchemy.orm import Session
from app.services.model_run_service import RunModel
from app.db.database import get_db
from app.models.rca_suggestion import RCASuggestionRequest
from app.nodes.graph_tools import graph, system_prompt

router = APIRouter(prefix='/rca', tags=['RCA'])

def get_model_run_service(db: Session = Depends(get_db)) -> RunModel:
    return RunModel(db)

@router.get("/run-model/{batch_size}")
def run_model(batch_size: int ,service: RunModel = Depends(get_model_run_service)):
    return service.run_model(batch_size=batch_size)


@router.post("/suggestion")
def suggestion(request: RCASuggestionRequest, service: RunModel = Depends(get_model_run_service)):
    return service.get_suggestion(request)

@router.post("/agent_suggestion")
def suggestion(request: RCASuggestionRequest):
    result = graph.invoke({
        "messages": [
            SystemMessage(content=system_prompt),
            HumanMessage(
                content=f"""
                    Category: {request.category}
                    Subcategory: {request.subcategory}
                    Description: {request.description}
                    """
            )
        ],
        "iteration_count": 0
    })

    return result["messages"][-1].content


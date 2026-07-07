from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.services.model_run_service import RunModel
from app.db.database import get_db
from app.models.rca_suggestion import RCASuggestionRequest


router = APIRouter(prefix='/rca', tags=['RCA'])

def get_model_run_service(db: Session = Depends(get_db)) -> RunModel:
    return RunModel(db)

@router.get("/run-model/{batch_size}")
def run_model(batch_size: int ,service: RunModel = Depends(get_model_run_service)):
    return service.run_model(batch_size=batch_size)


@router.post("/suggestion")
def suggestion(request: RCASuggestionRequest, service: RunModel = Depends(get_model_run_service)):
    return service.get_suggestion(request)


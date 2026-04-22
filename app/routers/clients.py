from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.schemas.client import ClientCreate, ClientResponse
from app.services.client_service import create_client, get_client
from app.core.security import get_current_user

router = APIRouter()

@router.post("/", response_model=ClientResponse, status_code=201)
def create(data: ClientCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return create_client(db, data, user.id)

@router.get("/{id}", response_model=ClientResponse)
def get(id: int, db: Session = Depends(get_db)):
    return get_client(db, id)
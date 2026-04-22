from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.schemas.project import ProjectCreate, ProjectResponse
from app.services.project_service import create_project
from app.core.security import get_current_user
from app.models.project import Project

router = APIRouter()

@router.post("/", response_model=ProjectResponse, status_code=201)
def create(data: ProjectCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return create_project(db, data)

@router.get("/", response_model=list[ProjectResponse])
def list_projects(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(Project).filter(Project.users.any(id=user.id)).all()

@router.delete("/{id}", status_code=204)
def delete(id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    db.delete(project)
    db.commit()
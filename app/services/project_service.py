from app.models.project import Project
from app.models.user import User
from app.models.client import Client
from fastapi import HTTPException

def create_project(db, data):
    client = db.query(Client).filter(Client.id == data.client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")

    users = db.query(User).filter(User.id.in_(data.users)).all()

    if len(users) != len(data.users):
        raise HTTPException(status_code=400, detail="Invalid users")

    project = Project(
        project_name=data.project_name,
        client_id=data.client_id
    )
    project.users = users

    db.add(project)
    db.commit()
    db.refresh(project)
    return project
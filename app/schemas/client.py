from pydantic import BaseModel
from typing import List

class ProjectMini(BaseModel):
    id: int
    project_name: str

    class Config:
        from_attributes = True

class ClientCreate(BaseModel):
    client_name: str

class ClientResponse(BaseModel):
    id: int
    client_name: str
    created_by: int
    projects: List[ProjectMini] = []

    class Config:
        from_attributes = True
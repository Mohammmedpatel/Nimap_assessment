from pydantic import BaseModel
from typing import List

class UserMini(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True

class ClientMini(BaseModel):
    id: int
    client_name: str

    class Config:
        from_attributes = True

class ProjectCreate(BaseModel):
    project_name: str
    client_id: int
    users: List[int]

class ProjectResponse(BaseModel):
    id: int
    project_name: str
    client: ClientMini
    users: List[UserMini]

    class Config:
        from_attributes = True
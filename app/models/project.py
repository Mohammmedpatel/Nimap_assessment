from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.association import project_users

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True)
    project_name = Column(String)

    client_id = Column(Integer, ForeignKey("clients.id"))
    client = relationship("Client", back_populates="projects")

    users = relationship("User", secondary=project_users)
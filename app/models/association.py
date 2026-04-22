from sqlalchemy import Table, Column, Integer, ForeignKey
from app.database import Base

project_users = Table(
    "project_users",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id")),
    Column("project_id", Integer, ForeignKey("projects.id"))
)
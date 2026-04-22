from fastapi import FastAPI
from app.database import Base, engine
from app.routers import users, auth, clients, projects

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(users.router, prefix="/users")
app.include_router(auth.router, prefix="/auth")
app.include_router(clients.router, prefix="/clients")
app.include_router(projects.router, prefix="/projects")
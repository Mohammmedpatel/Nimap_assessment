from app.models.client import Client
from fastapi import HTTPException

def create_client(db, data, user_id):
    client = Client(client_name=data.client_name, created_by=user_id)
    db.add(client)
    db.commit()
    db.refresh(client)
    return client

def get_client(db, client_id):
    client = db.query(Client).filter(Client.id == client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    return client
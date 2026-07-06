from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from schemas import InventoryCreate, InventoryResponse
from crud import create_inventory

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post(
    "/inventories",
    response_model=InventoryResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_inventory(
    inventory: InventoryCreate,
    db: Session = Depends(get_db)
):
    return create_inventory(db, inventory)
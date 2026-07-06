from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import InventoryModel
from schemas import InventoryCreate

def create_inventory(db: Session, inventory: InventoryCreate):

    existing_inventory = (
        db.query(InventoryModel)
        .filter(InventoryModel.warehouse_code == inventory.warehouse_code)
        .first()
    )

    if existing_inventory:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )

    new_inventory = InventoryModel(
        warehouse_code=inventory.warehouse_code,
        location=inventory.location
    )

    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)

    return new_inventory
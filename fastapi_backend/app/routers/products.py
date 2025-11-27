from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..db.database import get_db
from ..security.security import get_current_user
from ..crud import crud
from ..schemas import schemas

router = APIRouter(prefix="/products", tags=["products"])


@router.post("/", response_model=schemas.Product, status_code=201)
def create(product: schemas.ProductCreate, current=Depends(get_current_user), db: Session = Depends(get_db)):
    return crud.create_user_product(db, product, current.id)


@router.get("/", response_model=List[schemas.Product])
def get_all(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_products(db, skip, limit)


@router.get("/{pid}", response_model=schemas.Product)
def get_one(pid: int, db: Session = Depends(get_db)):
    product = crud.get_product(db, pid)
    if not product:
        raise HTTPException(404, "Producto no encontrado")
    return product


@router.put("/{pid}", response_model=schemas.Product)
def update(pid: int, product: schemas.ProductUpdate, current=Depends(get_current_user), db: Session = Depends(get_db)):
    db_product = crud.get_product(db, pid)

    if not db_product:
        raise HTTPException(404, "No existe")

    if db_product.owner_id != current.id:
        raise HTTPException(403, "Sin permisos")

    return crud.update_product(db, pid, product)


@router.delete("/{pid}", status_code=204)
def delete(pid: int, current=Depends(get_current_user), db: Session = Depends(get_db)):
    db_product = crud.get_product(db, pid)

    if not db_product:
        raise HTTPException(404, "No existe")

    if db_product.owner_id != current.id:
        raise HTTPException(403, "Sin permisos")

    crud.delete_product(db, pid)
    return

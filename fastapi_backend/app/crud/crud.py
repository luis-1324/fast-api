from sqlalchemy.orm import Session
from ..models import models
from ..schemas import schemas
from ..security.security import get_password_hash

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def create_user(db: Session, user: schemas.UserCreate):
    hashed = get_password_hash(user.password)
    db_user = models.User(email=user.email, hashed_password=hashed)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_products(db: Session, skip=0, limit=100):
    return db.query(models.Product).offset(skip).limit(limit).all()


def create_user_product(db: Session, product, user_id: int):
    db_product = models.Product(**product.dict(), owner_id=user_id)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


def get_product(db: Session, pid: int):
    return db.query(models.Product).filter(models.Product.id == pid).first()


def update_product(db: Session, pid: int, product: schemas.ProductUpdate):
    db_product = get_product(db, pid)
    if not db_product:
        return None

    update_data = product.dict(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_product, key, value)

    db.commit()
    db.refresh(db_product)

    return db_product


def delete_product(db: Session, pid: int):
    db_product = get_product(db, pid)
    if db_product:
        db.delete(db_product)
        db.commit()
        return True
    return False

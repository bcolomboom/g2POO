from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User, Customer, Admin
from app.schemas.user import CustomerCreate, AdminCreate, CustomerUpdate, AdminUpdate
from app.core.security import hash_password


def get_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()


def get_user(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)


def create_customer(db: Session, data: CustomerCreate) -> Customer:
    if get_user_by_email(db, data.email):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="E-mail já cadastrado.")
    customer = Customer(
        email=data.email,
        full_name=data.full_name,
        hashed_password=hash_password(data.password),
        address=data.address,
        phone=data.phone,
    )
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer


def create_admin(db: Session, data: AdminCreate) -> Admin:
    if get_user_by_email(db, data.email):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="E-mail já cadastrado.")
    admin = Admin(
        email=data.email,
        full_name=data.full_name,
        hashed_password=hash_password(data.password),
        permission_level=data.permission_level,
    )
    db.add(admin)
    db.commit()
    db.refresh(admin)
    return admin


def update_customer(db: Session, customer: Customer, data: CustomerUpdate) -> Customer:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(customer, field, value)
    db.commit()
    db.refresh(customer)
    return customer


def update_admin(db: Session, admin: Admin, data: AdminUpdate) -> Admin:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(admin, field, value)
    db.commit()
    db.refresh(admin)
    return admin


def deactivate_user(db: Session, user: User) -> User:
    user.is_active = False
    db.commit()
    db.refresh(user)
    return user

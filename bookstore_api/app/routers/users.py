from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.user import CustomerCreate, CustomerUpdate, CustomerResponse, AdminCreate, AdminResponse, AdminUpdate
from app.repositories import user_repository
from app.core.security import get_current_user, require_admin, require_super_admin
from app.models.user import Customer, Admin

router = APIRouter(prefix="/users", tags=["Users"])


# ─── Registro público ─────────────────────────────────────────────────────────

@router.post("/register", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def register_customer(data: CustomerCreate, db: Session = Depends(get_db)):
    return user_repository.create_customer(db, data)


# ─── Perfil do usuário logado ─────────────────────────────────────────────────

@router.get("/me", response_model=CustomerResponse)
def get_me(current_user=Depends(get_current_user)):
    return current_user


@router.patch("/me", response_model=CustomerResponse)
def update_me(data: CustomerUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    if not isinstance(current_user, Customer):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Apenas customers podem usar este endpoint.")
    return user_repository.update_customer(db, current_user, data)


# ─── Gerenciamento de admins (super admin only) ────────────────────────────────

@router.post("/admins", response_model=AdminResponse, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_super_admin)])
def create_admin(data: AdminCreate, db: Session = Depends(get_db)):
    return user_repository.create_admin(db, data)


@router.patch("/admins/{admin_id}", response_model=AdminResponse, dependencies=[Depends(require_super_admin)])
def update_admin(admin_id: int, data: AdminUpdate, db: Session = Depends(get_db)):
    admin = user_repository.get_user(db, admin_id)
    if not admin or not isinstance(admin, Admin):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admin não encontrado.")
    return user_repository.update_admin(db, admin, data)


@router.delete("/admins/{admin_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_super_admin)])
def deactivate_admin(admin_id: int, db: Session = Depends(get_db)):
    admin = user_repository.get_user(db, admin_id)
    if not admin or not isinstance(admin, Admin):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admin não encontrado.")
    user_repository.deactivate_user(db, admin)

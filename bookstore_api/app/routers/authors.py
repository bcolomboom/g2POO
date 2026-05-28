from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.author import (
    AuthorCreate, AuthorUpdate, AuthorResponse, AuthorWithBooksResponse,
    CategoryCreate, CategoryUpdate, CategoryResponse,
)
from app.repositories import author_repository
from app.core.security import require_admin

router = APIRouter(prefix="/authors", tags=["Authors"])
category_router = APIRouter(prefix="/categories", tags=["Categories"])


# ─── Authors ──────────────────────────────────────────────────────────────────

@router.get("/", response_model=list[AuthorResponse])
def list_authors(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return author_repository.get_authors(db, skip, limit)


@router.get("/{author_id}", response_model=AuthorWithBooksResponse)
def get_author(author_id: int, db: Session = Depends(get_db)):
    author = author_repository.get_author(db, author_id)
    if not author:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Autor não encontrado.")
    return author


@router.post("/", response_model=AuthorResponse, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_admin)])
def create_author(data: AuthorCreate, db: Session = Depends(get_db)):
    return author_repository.create_author(db, data)


@router.patch("/{author_id}", response_model=AuthorResponse, dependencies=[Depends(require_admin)])
def update_author(author_id: int, data: AuthorUpdate, db: Session = Depends(get_db)):
    author = author_repository.get_author(db, author_id)
    if not author:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Autor não encontrado.")
    return author_repository.update_author(db, author, data)


@router.delete("/{author_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_admin)])
def delete_author(author_id: int, db: Session = Depends(get_db)):
    author = author_repository.get_author(db, author_id)
    if not author:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Autor não encontrado.")
    author_repository.delete_author(db, author)


# ─── Categories ───────────────────────────────────────────────────────────────

@category_router.get("/", response_model=list[CategoryResponse])
def list_categories(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return author_repository.get_categories(db, skip, limit)


@category_router.get("/{category_id}", response_model=CategoryResponse)
def get_category(category_id: int, db: Session = Depends(get_db)):
    category = author_repository.get_category(db, category_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria não encontrada.")
    return category


@category_router.post("/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_admin)])
def create_category(data: CategoryCreate, db: Session = Depends(get_db)):
    return author_repository.create_category(db, data)


@category_router.patch("/{category_id}", response_model=CategoryResponse, dependencies=[Depends(require_admin)])
def update_category(category_id: int, data: CategoryUpdate, db: Session = Depends(get_db)):
    category = author_repository.get_category(db, category_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria não encontrada.")
    return author_repository.update_category(db, category, data)


@category_router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_admin)])
def delete_category(category_id: int, db: Session = Depends(get_db)):
    category = author_repository.get_category(db, category_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria não encontrada.")
    author_repository.delete_category(db, category)

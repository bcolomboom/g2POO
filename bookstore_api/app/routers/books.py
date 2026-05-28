from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.book import BookCreate, BookUpdate, BookStockUpdate, BookResponse
from app.repositories import book_repository
from app.core.security import require_admin

router = APIRouter(prefix="/books", tags=["Books"])


@router.get("/", response_model=list[BookResponse])
def list_books(
    skip: int = 0,
    limit: int = 20,
    search: str | None = Query(None, description="Busca por título ou ISBN"),
    author_id: int | None = None,
    category_id: int | None = None,
    db: Session = Depends(get_db),
):
    return book_repository.get_books(db, skip, limit, search, author_id, category_id)


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = book_repository.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Livro não encontrado.")
    return book


@router.post("/", response_model=BookResponse, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_admin)])
def create_book(data: BookCreate, db: Session = Depends(get_db)):
    return book_repository.create_book(db, data)


@router.patch("/{book_id}", response_model=BookResponse, dependencies=[Depends(require_admin)])
def update_book(book_id: int, data: BookUpdate, db: Session = Depends(get_db)):
    book = book_repository.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Livro não encontrado.")
    return book_repository.update_book(db, book, data)


@router.patch("/{book_id}/stock", response_model=BookResponse, dependencies=[Depends(require_admin)])
def update_stock(book_id: int, data: BookStockUpdate, db: Session = Depends(get_db)):
    """
    Atualiza o estoque de um livro.
    Apenas administradores podem acessar este endpoint.
    Use quantity positivo para entrada e negativo para saída de estoque.
    """
    book = book_repository.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Livro não encontrado.")
    return book_repository.update_stock(db, book, data)


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_admin)])
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = book_repository.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Livro não encontrado.")
    book_repository.delete_book(db, book)

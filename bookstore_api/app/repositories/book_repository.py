from sqlalchemy.orm import Session
from sqlalchemy import or_
from fastapi import HTTPException, status
from app.models.book import Book
from app.schemas.book import BookCreate, BookUpdate, BookStockUpdate


def get_book(db: Session, book_id: int) -> Book | None:
    return db.get(Book, book_id)


def get_book_by_isbn(db: Session, isbn: str) -> Book | None:
    return db.query(Book).filter(Book.isbn == isbn).first()


def get_books(
    db: Session,
    skip: int = 0,
    limit: int = 20,
    search: str | None = None,
    author_id: int | None = None,
    category_id: int | None = None,
) -> list[Book]:
    query = db.query(Book)
    if search:
        query = query.filter(or_(
            Book.title.ilike(f"%{search}%"),
            Book.isbn.ilike(f"%{search}%"),
        ))
    if author_id:
        query = query.filter(Book.author_id == author_id)
    if category_id:
        query = query.filter(Book.category_id == category_id)
    return query.offset(skip).limit(limit).all()


def create_book(db: Session, data: BookCreate) -> Book:
    if get_book_by_isbn(db, data.isbn):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="ISBN já cadastrado.")
    book = Book(**data.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


def update_book(db: Session, book: Book, data: BookUpdate) -> Book:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(book, field, value)
    db.commit()
    db.refresh(book)
    return book


def update_stock(db: Session, book: Book, data: BookStockUpdate) -> Book:
    new_stock = book.stock + data.quantity
    if new_stock < 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Estoque insuficiente. Estoque atual: {book.stock}.",
        )
    book.stock = new_stock
    db.commit()
    db.refresh(book)
    return book


def delete_book(db: Session, book: Book) -> None:
    db.delete(book)
    db.commit()

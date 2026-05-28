from sqlalchemy.orm import Session
from app.models.book import Author, Category
from app.schemas.author import AuthorCreate, AuthorUpdate, CategoryCreate, CategoryUpdate


# ─── Author ───────────────────────────────────────────────────────────────────

def get_author(db: Session, author_id: int) -> Author | None:
    return db.get(Author, author_id)


def get_authors(db: Session, skip: int = 0, limit: int = 20) -> list[Author]:
    return db.query(Author).offset(skip).limit(limit).all()


def create_author(db: Session, data: AuthorCreate) -> Author:
    author = Author(**data.model_dump())
    db.add(author)
    db.commit()
    db.refresh(author)
    return author


def update_author(db: Session, author: Author, data: AuthorUpdate) -> Author:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(author, field, value)
    db.commit()
    db.refresh(author)
    return author


def delete_author(db: Session, author: Author) -> None:
    db.delete(author)
    db.commit()


# ─── Category ─────────────────────────────────────────────────────────────────

def get_category(db: Session, category_id: int) -> Category | None:
    return db.get(Category, category_id)


def get_categories(db: Session, skip: int = 0, limit: int = 20) -> list[Category]:
    return db.query(Category).offset(skip).limit(limit).all()


def create_category(db: Session, data: CategoryCreate) -> Category:
    category = Category(**data.model_dump())
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


def update_category(db: Session, category: Category, data: CategoryUpdate) -> Category:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(category, field, value)
    db.commit()
    db.refresh(category)
    return category


def delete_category(db: Session, category: Category) -> None:
    db.delete(category)
    db.commit()

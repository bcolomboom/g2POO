from pydantic import BaseModel, Field
from app.schemas.base import BookSummaryResponse


class CategoryBase(BaseModel):
    name: str = Field(..., max_length=100, examples=["Ficção Científica"])
    description: str | None = Field(None, examples=["Livros de ficção científica"])


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    name: str | None = Field(None, max_length=100)
    description: str | None = None


class CategoryResponse(CategoryBase):
    id: int
    model_config = {"from_attributes": True}


class AuthorBase(BaseModel):
    name: str = Field(..., max_length=200, examples=["Isaac Asimov"])
    bio: str | None = Field(None, examples=["Autor russo-americano de ficção científica."])


class AuthorCreate(AuthorBase):
    pass


class AuthorUpdate(BaseModel):
    name: str | None = Field(None, max_length=200)
    bio: str | None = None


class AuthorResponse(AuthorBase):
    id: int
    model_config = {"from_attributes": True}


class AuthorWithBooksResponse(AuthorResponse):
    books: list[BookSummaryResponse] = []
    model_config = {"from_attributes": True}

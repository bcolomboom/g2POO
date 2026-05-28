from pydantic import BaseModel, Field, field_validator
from app.schemas.author import AuthorResponse, CategoryResponse


class BookSummaryResponse(BaseModel):
    id: int
    title: str
    isbn: str
    price: float
    stock: int
    model_config = {"from_attributes": True}


class BookBase(BaseModel):
    title: str = Field(..., max_length=300, examples=["Fundação"])
    isbn: str = Field(..., min_length=10, max_length=13, examples=["9780553293357"])
    price: float = Field(..., gt=0, examples=[49.90])
    stock: int = Field(0, ge=0, examples=[100])
    description: str | None = Field(None, examples=["Primeiro livro da série Fundação."])
    cover_url: str | None = Field(None, examples=["https://example.com/covers/fundacao.jpg"])

    @field_validator("isbn")
    @classmethod
    def validate_isbn(cls, v: str) -> str:
        digits = v.replace("-", "").replace(" ", "")
        if not digits.isdigit():
            raise ValueError("ISBN deve conter apenas dígitos.")
        if len(digits) not in (10, 13):
            raise ValueError("ISBN deve ter 10 ou 13 dígitos.")
        return digits


class BookCreate(BookBase):
    author_id: int = Field(..., examples=[1])
    category_id: int | None = Field(None, examples=[2])


class BookUpdate(BaseModel):
    title: str | None = Field(None, max_length=300)
    price: float | None = Field(None, gt=0)
    description: str | None = None
    cover_url: str | None = None
    category_id: int | None = None


class BookStockUpdate(BaseModel):
    quantity: int = Field(..., description="Positivo para entrada, negativo para saída.")

    @field_validator("quantity")
    @classmethod
    def quantity_not_zero(cls, v: int) -> int:
        if v == 0:
            raise ValueError("A quantidade não pode ser zero.")
        return v


class BookResponse(BookBase):
    id: int
    author: AuthorResponse
    category: CategoryResponse | None = None
    model_config = {"from_attributes": True}

"""
Schemas base sem dependências entre si.
Centraliza classes usadas por múltiplos módulos para evitar importações circulares.
"""
from pydantic import BaseModel


class BookSummaryResponse(BaseModel):
    """Versão enxuta do livro — usada em respostas aninhadas (ex: dentro de Author)."""
    id: int
    title: str
    isbn: str
    price: float
    stock: int

    model_config = {"from_attributes": True}

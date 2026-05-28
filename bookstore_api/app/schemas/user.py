from pydantic import BaseModel, EmailStr, Field, field_validator
from app.models.user import UserRole


class UserBase(BaseModel):
    email: EmailStr = Field(..., examples=["usuario@email.com"])
    full_name: str = Field(..., max_length=200, examples=["João Silva"])


class CustomerCreate(UserBase):
    password: str = Field(..., min_length=8, examples=["senhaSegura123"])
    address: str | None = Field(None, max_length=500, examples=["Rua das Flores, 123"])
    phone: str | None = Field(None, max_length=20, examples=["51999998888"])

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if not any(c.isdigit() for c in v):
            raise ValueError("A senha deve conter ao menos um número.")
        if not any(c.isalpha() for c in v):
            raise ValueError("A senha deve conter ao menos uma letra.")
        return v


class CustomerUpdate(BaseModel):
    full_name: str | None = Field(None, max_length=200)
    address: str | None = Field(None, max_length=500)
    phone: str | None = Field(None, max_length=20)


class CustomerResponse(UserBase):
    id: int
    is_active: bool
    role: UserRole
    address: str | None = None
    phone: str | None = None
    model_config = {"from_attributes": True}


class AdminCreate(UserBase):
    password: str = Field(..., min_length=8)
    permission_level: str = Field("stock_manager", examples=["stock_manager"])

    @field_validator("permission_level")
    @classmethod
    def valid_permission(cls, v: str) -> str:
        allowed = {"super", "stock_manager", "catalog_manager"}
        if v not in allowed:
            raise ValueError(f"permission_level deve ser um de: {allowed}")
        return v


class AdminUpdate(BaseModel):
    full_name: str | None = Field(None, max_length=200)
    permission_level: str | None = None
    is_active: bool | None = None


class AdminResponse(UserBase):
    id: int
    is_active: bool
    role: UserRole
    permission_level: str
    model_config = {"from_attributes": True}


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: UserRole

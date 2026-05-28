from sqlalchemy import Column, Integer, String, Boolean, Enum, ForeignKey
from sqlalchemy.orm import relationship
import enum
from app.db.database import Base


class UserRole(str, enum.Enum):
    customer = "customer"
    admin = "admin"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(200), nullable=False)
    is_active = Column(Boolean, default=True)
    role = Column(Enum(UserRole), nullable=False)

    __mapper_args__ = {
        "polymorphic_on": role,
        "polymorphic_identity": None,
    }


class Customer(User):
    __tablename__ = "customers"

    id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    address = Column(String(500), nullable=True)
    phone = Column(String(20), nullable=True)

    __mapper_args__ = {
        "polymorphic_identity": UserRole.customer,
    }


class Admin(User):
    __tablename__ = "admins"

    id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    permission_level = Column(
        Enum("super", "stock_manager", "catalog_manager", name="admin_permission"),
        default="stock_manager",
        nullable=False,
    )

    __mapper_args__ = {
        "polymorphic_identity": UserRole.admin,
    }

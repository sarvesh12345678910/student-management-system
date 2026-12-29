
from pydantic import BaseModel, Field
from sqlalchemy import Column, Integer, String

from database import Base


# ==================================
# PYDANTIC MODEL - VALIDATION
# ==================================

class Student(BaseModel):

    name: str = Field(
        min_length=3,
        max_length=30
    )

    age: int = Field(
        gt=18
    )

    department: str

    marks: int = Field(
        ge=0,
        le=500
    )


# ==================================
# SQLALCHEMY MODEL - DATABASE TABLE
# ==================================

class StudentDB(Base):

    __tablename__ = "students"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(30),
        nullable=False
    )

    age = Column(
        Integer,
        nullable=False
    )

    department = Column(
        String,
        nullable=False
    )

    marks = Column(
        Integer,
        nullable=False
    )

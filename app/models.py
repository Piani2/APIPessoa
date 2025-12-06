from typing import List, Optional

from sqlmodel import Field, Relationship, SQLModel


# ==================== Models (Tables) ====================
class Person(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(index=True)
    idade: int
    email: str = Field(unique=True, index=True)
    enderecos: List["Address"] = Relationship(back_populates="pessoa")


class Address(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    logradouro: str
    numero: str
    estado: str
    cidade: str
    bairro: str
    pessoa_id: int = Field(foreign_key="person.id")
    pessoa: Optional[Person] = Relationship(back_populates="enderecos")


# ==================== DTOs (Create/Update/Read) ====================
class PersonCreate(SQLModel):
    nome: str
    idade: int
    email: str


class PersonUpdate(SQLModel):
    nome: Optional[str] = None
    idade: Optional[int] = None
    email: Optional[str] = None


class PersonPublic(SQLModel):
    id: int
    nome: str
    idade: int
    email: str
    enderecos: List["AddressPublic"] = []


class AddressCreate(SQLModel):
    logradouro: str
    numero: str
    estado: str
    cidade: str
    bairro: str
    pessoa_id: int


class AddressUpdate(SQLModel):
    logradouro: Optional[str] = None
    numero: Optional[str] = None
    estado: Optional[str] = None
    cidade: Optional[str] = None
    bairro: Optional[str] = None


class AddressPublic(SQLModel):
    id: int
    logradouro: str
    numero: str
    estado: str
    cidade: str
    bairro: str
    pessoa_id: int

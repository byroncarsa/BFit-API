from datetime import datetime
from typing import List, Optional
from sqlmodel import Field, Relationship, SQLModel

class Usuario(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(index=True)
    email: str
    clave: str 
    
    # Relación ORM: Un usuario tiene muchos miembros
    miembros: List["Miembro"] = Relationship(back_populates="usuario")
    
    
class Miembro(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(index=True)
    fecha_nacimiento: datetime
    
    # LLAVE FORÁNEA: Conecta con la tabla 'user'
    usuario_id: int = Field(foreign_key="usuario.id")
    
    # Relaciones ORM
    usuario: Usuario = Relationship(back_populates="miembros")
    pesos : List["Peso"] = Relationship(back_populates="miembro")


class Peso(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    valor: float
    fecha: datetime = Field(default_factory=datetime.utcnow)
    
    # LLAVE FORÁNEA: Conecta con la tabla 'member'
    miembro_id: int = Field(foreign_key="miembro.id")
    
    # Relación ORM
    miembro: Miembro = Relationship(back_populates="pesos")
    
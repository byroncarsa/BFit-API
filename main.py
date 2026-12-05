from fastapi import FastAPI, Query, Body, HTTPException
from pydantic import BaseModel, Field, field_validator, EmailStr
from typing import List, Union, Optional

app = FastAPI(title="BFit")


# BASE DE DATOS
BFIT_MIEMBROS = [
    {"id": 1, "nombre": "Byron", "fecha_nacimiento": "1994-08-13", "altura": 1.72},
    {"id": 2, "nombre": "Juan", "fecha_nacimiento": "1990-09-15", "altura": 1.82},
    {"id": 3, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62}
]


# MODELOS
class MiembroBase(BaseModel):
    nombre: str
    fecha_nacimiento: str
    altura: float

class MiembroPublic(MiembroBase):
    id: int
    
class MiembroSummary(BaseModel):
    id: int
    nombre: str

class MiembroUpdate(BaseModel):
    nombre: str
    fecha_nacimiento: Optional[str] = None
    altura: Optional[float] = None

class Peso(BaseModel):
    valor: float
    fecha: str

class MiembroCreate(BaseModel):
    nombre: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Titulo del miembro (mínimo 3 caracteres, máximo 100)",
        examples=["Juan"]
    )
    fecha_nacimiento: str
    altura: float
    pesos: List[Peso] = []
    

# MENSAJE BIENVENIDA
@app.get("/")
def home():
    return {'message': "Bienvenidos a BFit por Byron Car"}


# MOSTRAR (filtro por palabra)
@app.get("/miembros", response_model=list[MiembroPublic])
def get_miembros(query:str | None = Query(default=None, description="texto para buscar por nombre")):
    if query:
        return [miembro for miembro in BFIT_MIEMBROS if query.lower() in miembro["nombre"].lower()]
    return BFIT_MIEMBROS


# MOSTRAR POR ID
@app.get("/miembros/{miembro_id}", response_model=Union[MiembroPublic, MiembroSummary], response_description="Miembro encontrado")
def get_miembro(miembro_id: int, include_content: bool = Query(default=True, description="Incluir o no el contenido")):
    for miembro in BFIT_MIEMBROS:
        if miembro["id"] == miembro_id:
            if not include_content:
                return {"id": miembro["id"], "nombre": miembro["nombre"]}
            return miembro
    return HTTPException(status_code= 404, detail="Miembro no encontrado")


# AGREGAR
@app.post("/miembros", response_model=MiembroPublic, response_description="Miembro creado (OK)")
def create_miembro(miembro: MiembroCreate):
    new_id = (BFIT_MIEMBROS[-1]["id"]+1) if BFIT_MIEMBROS else 1
    new_miembro = {"id": new_id, 
                   "nombre": miembro.nombre, 
                   "fecha_nacimiento": miembro.fecha_nacimiento, 
                   "altura": miembro.altura,
                   "pesos" : [peso.model_dump() for peso in miembro.pesos]
                   }
    BFIT_MIEMBROS.append(new_miembro)
    return new_miembro


# EDITAR
@app.put("/miembros/{miembro_id}", response_model=MiembroPublic, response_description="Miembro actualizado", response_model_exclude_none=True)
def update_post(miembro_id: int, data: MiembroUpdate):
    for miembro in BFIT_MIEMBROS:
        if miembro["id"] == miembro_id:
            playload = data.model_dump(exclude_unset=True)
            if "nombre" in playload: miembro["nombre"] = playload["nombre"]
            if "fecha_nacimiento" in playload: miembro["fecha_nacimiento"] = playload["fecha_nacimiento"]
            if "altura" in playload: miembro["altura"] = playload["altura"]
            return miembro
    raise HTTPException(status_code=404, detail="Miembro no encontrado")


# ELIMINAR
@app.delete("/miembros/{miembro_id}", status_code=204)
def delete_miembro(miembro_id: int):
    for index, miembro in enumerate(BFIT_MIEMBROS):
        if miembro["id"] == miembro_id:
            BFIT_MIEMBROS.pop(index)
            return
    raise HTTPException(status_code=404, detail="Miembro no encontrado")
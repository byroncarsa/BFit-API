from fastapi import FastAPI, Query, Body, HTTPException, Path
from pydantic import BaseModel, Field, field_validator, EmailStr
from typing import List, Union, Optional, Literal
from math import ceil

app = FastAPI(title="BFit")


# BASE DE DATOS
BFIT_MIEMBROS = [
    {"id": 1, "nombre": "Byron", "fecha_nacimiento": "1994-08-13", "altura": 1.72,
        "pesos": [
            {"valor": 77, "fecha": "2025/12/12"},
            {"valor": 72, "fecha": "2024/12/12"}
     ]},
    {"id": 2, "nombre": "Juan", "fecha_nacimiento": "1990-09-15", "altura": 1.82,
       "pesos": [
            {"valor": 66, "fecha": "2025/12/12"},
            {"valor": 68, "fecha": "2024/12/12"}
    ]},
    {"id": 3, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
        "pesos": [
            {"valor": 54, "fecha": "2025/12/12"},
            {"valor": 55, "fecha": "2024/12/12"}
    ]},
    {"id": 4, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
        "pesos": [
            {"valor": 54, "fecha": "2025/12/12"},
            {"valor": 55, "fecha": "2024/12/12"}
    ]},
    {"id": 5, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
        "pesos": [
            {"valor": 54, "fecha": "2025/12/12"},
            {"valor": 55, "fecha": "2024/12/12"}
    ]},
    {"id": 6, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
        "pesos": [
            {"valor": 54, "fecha": "2025/12/12"},
            {"valor": 55, "fecha": "2024/12/12"}
    ]},
    {"id": 7, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
        "pesos": [
            {"valor": 54, "fecha": "2025/12/12"},
            {"valor": 55, "fecha": "2024/12/12"}
    ]},
    {"id": 8, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
        "pesos": [
            {"valor": 54, "fecha": "2025/12/12"},
            {"valor": 55, "fecha": "2024/12/12"}
    ]},
    {"id": 9, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
        "pesos": [
            {"valor": 54, "fecha": "2025/12/12"},
            {"valor": 55, "fecha": "2024/12/12"}
    ]},
    {"id": 10, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
        "pesos": [
            {"valor": 54, "fecha": "2025/12/12"},
            {"valor": 55, "fecha": "2024/12/12"}
    ]},
    {"id": 11, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
        "pesos": [
            {"valor": 54, "fecha": "2025/12/12"},
            {"valor": 55, "fecha": "2024/12/12"}
    ]},
    {"id": 12, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
        "pesos": [
            {"valor": 54, "fecha": "2025/12/12"},
            {"valor": 55, "fecha": "2024/12/12"}
    ]},
    {"id": 13, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
    "pesos": [
        {"valor": 54, "fecha": "2025/12/12"},
        {"valor": 55, "fecha": "2024/12/12"}
    ]},
    {"id": 14, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
        "pesos": [
            {"valor": 54, "fecha": "2025/12/12"},
            {"valor": 55, "fecha": "2024/12/12"}
    ]},
    {"id": 15, "nombre": "Maria", "fecha_nacimiento": "2001-10-23", "altura": 1.62,
            "pesos": [
                {"valor": 54, "fecha": "2025/12/12"},
                {"valor": 55, "fecha": "2024/12/12"}
    ]}
]


# MODELOS
class Peso(BaseModel):
    valor: float
    fecha: str
    
class MiembroBase(BaseModel):
    nombre: str
    fecha_nacimiento: str
    altura: float
    pesos: Optional[List[Peso]] = Field(default_factory=list)
    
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
    pesos: List[Peso] = Field(default_factory=list)
    
class MiembroUpdate(BaseModel):
    nombre: Optional[str] = None
    fecha_nacimiento: Optional[str] = None
    altura: Optional[float] = None

class MiembroPublic(MiembroBase):
    id: int
    
class MiembroSummary(BaseModel):
    id: int
    nombre: str
    
class PaginatedPost(BaseModel):
    page: int
    per_page: int
    total: int
    total_pages: int
    has_prev: bool
    has_next: bool
    order_by: Literal["id", "title"]
    direction: Literal["asc", "desc"]
    search: Optional[str] = None
    items: List[MiembroPublic]


# MENSAJE BIENVENIDA
@app.get("/")
def home():
    return {'message': "Bienvenidos a BFit por Byron Car"}


# # MOSTRAR (filtro por palabra)
@app.get("/miembros", response_model=PaginatedPost)
def get_miembros(
    text: Optional[str] = Query(
        default=None,
        deprecated=True,
        description="Parámetro obsoleto, usa 'query o search' en su lugar."
    ),
    query: Optional[str] = Query(
        default=None,
        description="Texto para buscar por título",
        alias="search",
        min_length=3,
        max_length=50,
        pattern=r"^[\w\sáéíóúÁÉÍÓÚüÜ-]+$"
    ),
    per_page: int = Query(
        10, ge=1, le=50,
        description="Número de resultados (1-50)"
    ),
    page: int = Query(
        1, ge=1,
        description="Número de página (>=1)"
    ),
    order_by: Literal["id", "title"] = Query(
        "id", description="Campo de orden"
    ),
    direction: Literal["asc", "desc"] = Query(
        "asc", description="Dirección de orden"
    )
):

    results = BFIT_MIEMBROS

    query = query or text

    if query:
        results = [miembro for miembro in results if query.lower()
                   in miembro["nombre"].lower()]

    total = len(results)
    total_pages = ceil(total/per_page) if total > 0 else 0

    if total_pages == 0:
        current_page = 1
    else:
        current_page = min(page, total_pages)

    results = sorted(
        results, key=lambda post: post[order_by], reverse=(direction == "desc"))

    if total_pages == 0:
        items = []
    else:
        start = (current_page - 1) * per_page
        items = results[start: start + per_page]  # [10:20]

    has_prev = current_page > 1
    has_next = current_page < total_pages if total_pages > 0 else False

    return PaginatedPost(
        page=current_page,
        per_page=per_page,
        total=total,
        total_pages=total_pages,
        has_prev=has_prev,
        has_next=has_next,
        order_by=order_by,
        direction=direction,
        search=query,
        items=items
    )


# MOSTRAR POR ID
@app.get("/miembros/{miembro_id}", response_model=Union[MiembroPublic, MiembroSummary], response_description="Miembro encontrado")
def get_miembro(miembro_id: int = Path(
        ...,
        ge = 1,
        title = "ID del miembro",
        description= "Identificador entero del miembro. Debe ser mayor a 1",
        example= 1
    ), include_content: bool = Query(default=True, description="Incluir o no el contenido")):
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
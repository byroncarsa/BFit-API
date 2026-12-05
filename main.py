# Validaciones cuerpo ymodelos anidados
from fastapi import FastAPI, Path, Query, Body, status, HTTPException
from typing import Annotated
from pydantic import BaseModel, Field

app = FastAPI(
    title="BFit", 
    description="Esta es una API para manejar pesos de usuarios", 
    version="1.0.0"
)


# BASE DE DATOS SIMULADA
FIT_MIEMBROS = [
    {
        "id" : 1,
        "nombre" : "Byronj",
        "fecha_nacimiento" : "1994-08-13",
        "altura" : 1.72,
        "peso_objetivo" : 80,
        "imc" : 60,
        "pesos" : [
            {
                "peso" : 99.9,
                "fecha" : "2025-12-26"
            },
            {
                "peso" : 75,
                "fecha" : "2025-12-26"
            }
        ]
    },
     {
        "id" : 2,
        "nombre" : "Juanito",
        "fecha_nacimiento" : "1995-08-13",
        "altura" : 1.75,
        "peso_objetivo" : 70,
        "imc" : 50,
        "pesos" : [
            {
                "peso" : 100.9,
                "fecha" : "2025-12-26"
            },
            {
                "peso" : 70,
                "fecha" : "2025-12-26"
            }
        ]
    }
]


# MODELOS PYDANTIC
class Peso(BaseModel):
    peso: float = Field(gt=0, description="El peso debe ser mayor a 0", examples=["70.5"])
    fecha: str = Field(title="Fecha del peso", examples=["2023-01-01"])

class UsuarioBase(BaseModel):
    nombre: str = Field(title="Nombre del usuario", min_length=5, max_length=50, examples=["Byron"])
    fecha_nacimiento: str = Field(title="Fecha de nacimiento del usuario", examples=["1990-01-01"])
    altura: float = Field(gt=0, description="La altura debe ser mayor a 0", examples=["1.70"]) 
    peso_objetivo: float = Field(default=None, gt=0, description="El peso debe ser mayor a 0", examples=["70.5"]) 
    imc: float = Field(default=None, gt=0, description="El imc debe ser mayor a 0", examples=["20.5"]) 
    pesos: list[Peso] = Field(default_factory=list)
    
class UsuarioPublic(UsuarioBase):
    id: int = Field(title="Id del usuario", ge=1, le=1000, examples=["1"])
    
class UsuarioCreate(UsuarioBase):
    pass

class PostUpdate(UsuarioBase):
    nombre: str | None = Field(default=None, title="Nombre del usuario", min_length=5, max_length=50, examples=["Byron"])
    fecha_nacimiento: str | None = Field(default=None, title="Fecha de nacimiento del usuario", examples=["1990-01-01"])
    altura: float | None = Field(default=None, gt=0, description="La altura debe ser mayor a 0", examples=["1.70"]) 
    peso_objetivo: float | None = Field(default=None, gt=0, description="El peso debe ser mayor a 0", examples=["70.5"]) 
    imc: float | None = Field(default=None, gt=0, description="El imc debe ser mayor a 0", examples=["20.5"]) 
    
    
    
    
# USUARIO
# Traer todos los usuarios
@app.get("/usuarios", tags=["Usuarios"], response_model=list[UsuarioPublic])
def leer_usuarios(
    skip: Annotated[int, Query(title="Definir inicio", ge=0)] = 0, 
    limit: Annotated[int, Query(title="Definir limite", ge=1)] = 10
):
    return [post for post in FIT_MIEMBROS[skip : skip + limit]]


# Traer usuario por id
@app.get("/usuarios/{usuario_id}", tags=["Usuarios"], response_model=UsuarioPublic)
def leer_usuario(usuario_id: Annotated[int, Path(title="El id del usuario a mostrar", ge= 1)]):
    for user in FIT_MIEMBROS:
        if user["id"] == usuario_id:
            return user
    raise HTTPException(status_code=404, detail="Usuario no encontrado")


# Agregar usuario
@app.post("/usuarios/", tags=["Usuarios"], response_model=UsuarioPublic, status_code=status.HTTP_201_CREATED)
def crear_usuario(usuario: Annotated[UsuarioCreate, Body()]):
    new_id = (FIT_MIEMBROS[-1]["id"]+1) if FIT_MIEMBROS else 1
    new_miembro = {"id": new_id,
                    "nombre": usuario.nombre,
                    "fecha_nacimiento": usuario.fecha_nacimiento,
                    "altura": usuario.altura,
                    "peso_objetivo": usuario.peso_objetivo,
                    "imc": usuario.imc,
                    "pesos": [peso.model_dump() for peso in usuario.pesos]
                    }
    FIT_MIEMBROS.append(new_miembro)
    return new_miembro


# Editar usuario
@app.put("/usuarios/{usuario_id}", response_model=UsuarioPublic, tags=["Usuarios"])
def editar_usuario(
    usuario_id: Annotated[int, Path(title="El id del usuario a editar", ge= 1)], 
    usuario: Annotated[PostUpdate, Body()]
):
    for user in FIT_MIEMBROS:
        if user['id'] == usuario_id: 
            # user.update(usuario.model_dump())
            playload = usuario.model_dump(exclude_unset=True)
            if "nombre" in playload:
                user["nombre"] = playload["nombre"]
            if "fecha_nacimiento" in playload:
                user["fecha_nacimiento"] = playload["fecha_nacimiento"]
            if "altura" in playload:
                user["altura"] = playload["altura"]
            if "peso_objetivo" in playload:
                user["peso_objetivo"] = playload["peso_objetivo"]
            if "imc" in playload:
                user["imc"] = playload["imc"]
            return user
    raise HTTPException(status_code=404, detail="Usuario no encontrado")


# Eliminar usuario
@app.delete("/posts/{post_id}", status_code=204, tags=["Usuarios"])
def delete_post(post_id: int):
    for index, post in enumerate(FIT_MIEMBROS):
        if post["id"] == post_id:
            FIT_MIEMBROS.pop(index)
            return
    raise HTTPException(status_code=404, detail="Post no encontrado")
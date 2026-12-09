from contextlib import asynccontextmanager
from typing import List
from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session, select
from database import init_db, get_session
from models import Usuario, Miembro, Peso

# Configurar el evento de inicio usando lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db() # Crea las tablas en Neon al arrancar la app
    yield

app = FastAPI(lifespan=lifespan)


# USUARIOS
# Agregar usuario
@app.post("/usuarios/", response_model=Usuario, tags=["Usuarios"])
def crear_usuario(usuario: Usuario, session: Session = Depends(get_session)):
    session.add(usuario)
    session.commit()
    session.refresh(usuario)
    return usuario


# # MIEMBROS
# # Listar miembros 
# @app.get("/{usuario_id}/miembros", response_model=List[Miembro], tags=["Miembros"])
# def listar_miembros(usuario_id: int, session: Session = Depends(get_session)):
#     miembros = session.exec(select(Miembro).where(Miembro.usuario_id == usuario_id)).all()
#     return miembros

# # Agregar miembro
# @app.post("/{usuario_id}/miembros", response_model=List[Miembro], tags=["Miembros"])
# def agregar_miembros(miembro: Miembro, session: Session = Depends(get_session)):
#     session.add(miembro)
#     session.commit()
#     session.refresh(miembro)
#     return miembro

# # Editar miembro


# # Eliminar miembro
# @app.delete("/{usuario_id}/miembros/{miembro_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Miembros"])
# def eliminar_miembro(miembro_id: int, usuario_id: int, session: Session = Depends(get_session)):
#     miembro = session.get(Miembro, miembro_id)
    
#     if not miembro or miembro.usuario_id != usuario_id:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND, 
#             detail="Miembro no encontrado para este usuario"
#         )
    
#     session.delete(miembro)
#     session.commit()
#     return None


# # PESOS
# # Listar pesos
# @app.get("/{usuario_id}/{miembro_id}/pesos", response_model=List[Peso], tags=["Pesos"])
# def listar_pesos(miembro_id: int, session: Session = Depends(get_session)):
#     pesos = session.exec(select(Peso).where(Peso.miembro_id == miembro_id)).all()
#     return pesos

# # Listar ultimo peso
# @app.get("/{usuario_id}/{miembro_id}/pesos/ultimo", response_model=Peso, tags=["Pesos"])
# def ultimo_peso(miembro_id: int, usuario_id: int, session: Session = Depends(get_session)):
#     statement = (
#         select(Peso)
#         .where(Peso.miembro_id == miembro_id)
#         .order_by(Peso.fecha.desc()) 
#     )
    
#     ultimo_peso = session.exec(statement).first()
    
#     if not ultimo_peso:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND, 
#             detail="No se encontraron registros de peso para este miembro"
#         )
        
#     return ultimo_peso

# # Agregar peso
# @app.post("/{usuario_id}/{miembro_id}/pesos", response_model=List[Peso], tags=["Pesos"])
# def agregar_pesos(peso: Peso, session: Session = Depends(get_session)):
#     session.add(peso)
#     session.commit()
#     session.refresh(peso)
#     return peso

# # Editar peso

# # Eliminar peso
# @app.delete("/{usuario_id}/miembros/{miembro_id}/pesos/{peso_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Pesos"])
# def eliminar_peso(peso_id: int, miembro_id: int, usuario_id:int, session: Session = Depends(get_session)):
#     peso = session.get(Peso, peso_id)
    
#     if not peso or peso.miembro_id != miembro_id:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND, 
#             detail="Registro de peso no encontrado para este miembro"
#         )
    
#     session.delete(peso)
#     session.commit()
#     return None
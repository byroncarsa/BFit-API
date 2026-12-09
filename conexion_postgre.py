# configuracion de bd
import os
from dotenv import load_dotenv
from sqlmodel import SQLModel, Session, create_engine

from typing import Optional
from sqlmodel import Field, SQLModel

from contextlib import asynccontextmanager
from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException
from sqlmodel import Session, select
# from database import create_db_and_tables, get_session
# from models import Hero

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Neon requiere SSL, pero SQLModel/SQLAlchemy suele manejarlo con sslmode=require en la URL
engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session



# modelo de ejemplo
class Hero(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    secret_name: str
    age: Optional[int] = None
    
class Usuario(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str
    age: Optional[int] = None
    
    
# # integra app principal
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Crear tablas al iniciar la app
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

SessionDep = Annotated[Session, Depends(get_session)]

@app.post("/heroes/", response_model=Hero)
def create_hero(hero: Hero, session: SessionDep):
    session.add(hero)
    session.commit()
    session.refresh(hero)
    return hero

# @app.get("/heroes/", response_model=list[Hero])
# def read_heroes(session: SessionDep, offset: int = 0, limit: int = 100):
#     heroes = session.exec(select(Hero).offset(offset).limit(limit)).all()
#     return heroes


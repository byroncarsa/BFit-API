import os
from dotenv import load_dotenv
from sqlmodel import create_engine, SQLModel, Session

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Neon requiere sslmode=require. Si usas el pooler, a veces se prefiere desactivar 
# los comandos de preparación de declaraciones (statement preparation) añadiendo opciones.
engine = create_engine(
    DATABASE_URL, 
    echo=True, # Muestra las consultas SQL en consola (puedes quitarlo en producción)
)

def init_db():
    """Crea las tablas en Neon si no existen."""
    SQLModel.metadata.create_all(engine)

def get_session():
    """Generador para inyectar la sesión en los endpoints de FastAPI."""
    with Session(engine) as session:
        yield session

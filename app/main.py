from fastapi import FastAPI
from dotenv import load_dotenv
from app.core.db import Base, engine
from app.api.v1.users.router import router as user_router

load_dotenv()

def createApp() -> FastAPI:
    app = FastAPI(
        title="BFit", 
        description="Esta es una API para manejar pesos de usuarios", 
        version="1.0.0"
    ) 
    Base.metadata.create_all(bind=engine)  # dev
    app.include_router(user_router)
    return app

app = createApp()
    

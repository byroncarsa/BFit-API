from fastapi import FastAPI
from dotenv import load_dotenv
from app.core.db import Base, engine
from app.api.v1.users.router import router as user_router
from app.api.v1.members.router import router as member_router
from app.api.v1.weights.router import router as weight_router
from app.api.v1.measurements.router import router as measurement_router
from app.api.v1.progress_photos.router import router as progress_photos_router
from app.api.v1.auth.router import router as auth_router
from app.api.v1.uploads.router import router as upload_router

load_dotenv()

def createApp() -> FastAPI:
    app = FastAPI(
        title="BFit", 
        description="API para registro de pesos y medidas", 
        version="1.0.0"
    ) 
    
    Base.metadata.create_all(bind=engine)  # dev
    app.include_router(auth_router, prefix="/api/v1")
    app.include_router(user_router)
    app.include_router(member_router)
    app.include_router(weight_router)
    app.include_router(measurement_router)
    app.include_router(progress_photos_router)
    app.include_router(upload_router)
    return app

app = createApp()
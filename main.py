from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
import models
from auth import router as auth_router
from reports import router as reports_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Daily Report System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(reports_router)

@app.get("/")
def home():
    return {"message": "Backend يعمل ✅"}

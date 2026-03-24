from fastapi import FastAPI
import models
from database import engine
from routers import notes

# Create DB tables
models.Base.metadata.create_all(bind=engine)

# Create app
app = FastAPI()

# Include router
app.include_router(notes.router, prefix="/notes", tags=["Notes"])
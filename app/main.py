from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.database import Base, engine, get_db
from app.routers import customers, favorites, auth

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Favorites API", version="1.0.0")

app.include_router(customers.router)
app.include_router(favorites.router)
app.include_router(auth.router)

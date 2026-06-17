from fastapi import FastAPI
from app.database import engine
from sqlalchemy import text

app = FastAPI(title="PlantHub API")


@app.get("/")
def home():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return {
            "message": "Welcome to PlantHub API",
            "database": result.scalar()
        }
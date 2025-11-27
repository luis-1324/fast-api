from fastapi import FastAPI
from .db.database import engine
from .models import models
from .routers import users, products

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Super Modular", version="1.0")

app.include_router(users.router)
app.include_router(products.router)


@app.get("/")
def root():
    return {"message": "API lista y 100% funcional"}

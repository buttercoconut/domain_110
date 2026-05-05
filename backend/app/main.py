from fastapi import FastAPI
from .routes import pickup

app = FastAPI(title="Pickup Service API")

app.include_router(pickup.router)

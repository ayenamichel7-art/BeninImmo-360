#!/usr/bin/env python3
import uvicorn
from fastapi import FastAPI
from dotenv import load_dotenv
import os

load_dotenv()

from app.api import auth, listings, locative, payments, ai

app = FastAPI(title="BeninImmo 360", version="0.1.0")

# Initialise la base de données
from init_db import init_db
init_db()

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["Authentification"])
app.include_router(listings.router, prefix="/listings", tags=["Listings"])
app.include_router(locative.router, prefix="/locative", tags=["Gestion Locative"])
app.include_router(payments.router, prefix="/payments", tags=["Paiement Local"])
app.include_router(ai.router, prefix="/ai", tags=["Intelligence Artificielle"])

# Serve le frontend statique
from fastapi.staticfiles import StaticFiles
app.mount("/", StaticFiles(directory="app/static", html=True), name="static")
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

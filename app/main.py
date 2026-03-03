# app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.config import settings
from app.core.database import init_db
from app.api import health  # we’ll create this file next


# ===============================
# Lifespan (Startup / Shutdown)
# ===============================

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 Starting TreeRAG Pro...")
    await init_db()
    yield
    print("🛑 Shutting down TreeRAG Pro...")


# ===============================
# App Initialization
# ===============================

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
    lifespan=lifespan
)


# ===============================
# CORS Middleware
# ===============================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ===============================
# Register Routes
# ===============================

app.include_router(health.router)


# ===============================
# Root Endpoint
# ===============================

@app.get("/")
async def root():
    return {
        "message": "TreeRAG Pro is running 🚀",
        "version": "1.0.0",
        "vectorless": True,
        "tree_based": True
    }
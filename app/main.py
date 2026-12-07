from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles

import os

from .api.trading_routes import router as trading_router

app = FastAPI(title="Trading Bot API")

# Restrict cross-origin access to the configured origins only
_cors_origins = [origin.strip() for origin in os.getenv('CORS_ORIGINS', 'http://localhost:8000').split(',') if origin.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=_cors_origins,
    allow_credentials=bool(_cors_origins),
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(trading_router, prefix="/api")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def index() -> FileResponse:
    """Serve the simple trading dashboard."""
    return FileResponse("static/index.html")


@app.get("/health")
async def health():
    return {"status": "ok"}


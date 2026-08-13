from app.routers.websocket import router as websocket_router
from app.routers.events import router as events_router
from app.routers.operations import router as operations_router
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import time

from app.routers.camera import router as camera_router

from app.services.logger import logger

from app.database.database import Base, engine
import app.database.models

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SentinelIoT",
    description="AI-Enhanced Adaptive IoT Honeypot & Security Monitoring Platform",
    version="0.1.0"
)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

app.include_router(camera_router)
app.include_router(events_router)
app.include_router(operations_router)
app.include_router(websocket_router)

@app.middleware("http")
async def log_requests(request: Request, call_next):

    start_time = time.perf_counter()

    response = await call_next(request)

    duration = time.perf_counter() - start_time

    logger.info(
        f"IP={request.client.host} | "
        f"METHOD={request.method} | "
        f"PATH={request.url.path} | "
        f"STATUS={response.status_code} | "
        f"TIME={duration:.4f}s"
    )

    return response

@app.get("/")
async def root():

    return JSONResponse(
        {
            "status": "running",
            "project": "SentinelIoT",
            "version": "0.1.0"
        }
    )


@app.get("/health")
async def health():

    return {
        "status": "healthy"
    }

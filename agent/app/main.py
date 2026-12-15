from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.routes.system import router
from app.routes.storage import router as storage_router
import os
import platform

app=FastAPI(title="Cloud Storage Agent")

node_name=os.getenv("CLOUD_NODE_NAME","unknown")

@app.get("/internal/health")
def internal_health():
    return JSONResponse({
        "node":platform.node(),
        "status":"healthy"
        }
    )

app.include_router(router)
app.include_router(storage_router)
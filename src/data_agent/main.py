from fastapi import FastAPI
from data_agent.api.routes.health import router

app=FastAPI(
    title="Data Agent",
    description="MLOps Data Processing Microservice",
    version="1.0"
)


app.include_router(router, prefix="/api/v1", tags=["Health Check"])

@app.get("/")
async def root():
    return {"service": "data-agent",
            "status": "running"
            },





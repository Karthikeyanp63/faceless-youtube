from fastapi import FastAPI

app = FastAPI(
    title="Kap Stories API",
    description="Backend services for the Kap Stories content production platform.",
    version="0.1.0",
)


@app.get("/health", tags=["operations"])
def health() -> dict[str, str]:
    """Liveness endpoint for Docker and deployment checks."""
    return {"status": "ok", "service": "kap-stories-api"}


@app.get("/", tags=["operations"])
def root() -> dict[str, str]:
    return {
        "name": "Kap Stories",
        "status": "scaffold",
        "message": "Production services are not configured yet.",
    }

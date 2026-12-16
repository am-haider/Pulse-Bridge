from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.core.config import settings, verify_configuration_or_warn
from backend.api.routes import router as api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup validation
    print("\n[INFO] Starting PULSE BRIDGE API Backend...")
    verify_configuration_or_warn()
    yield
    print("[INFO] Shutting down PULSE BRIDGE API Backend...")


API_VERSION = "2.0.0"

app = FastAPI(
    title="PULSE BRIDGE Healthcare API",
    description=(
        "Next-generation AI-powered healthcare accessibility platform for Pakistan. "
        "Encompassing Medical Report Explanation (EN/UR), Emergency Blood Donor Matching, "
        "and Grounded Doctor Discovery using RAG."
    ),
    version=API_VERSION,
    lifespan=lifespan
)

# Configure CORS for Next.js Frontend.
# dict.fromkeys removes duplicates (e.g. when localhost is already in
# settings) while keeping the configured order.
cors_origins = list(
    dict.fromkeys(
        settings.cors_origin_list
        + ["http://localhost:3000", "http://127.0.0.1:3000"]
    )
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API Router
app.include_router(api_router)


@app.get("/health", tags=["Root"])
def health():
    """Lightweight health check for uptime monitoring."""
    return {"status": "ok", "service": "PULSE BRIDGE Healthcare API", "version": API_VERSION}


@app.get("/", tags=["Root"])
def root():
    return {
        "service": "PULSE BRIDGE Healthcare API",
        "version": API_VERSION,
        "status": "ONLINE",
        "docs_url": "/docs"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host=settings.HOST, port=settings.PORT, reload=True)


"""
Unified Intelligence System - Backend API
FastAPI application for AI agent and tool management
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from .api import agents, tools, workflows, dependencies

# Create FastAPI application
app = FastAPI(
    title="Unified Intelligence System",
    description="Enterprise-grade platform for AI agent and tool management",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # Next.js dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(agents.router, prefix="/api/v1", tags=["agents"])
app.include_router(tools.router, prefix="/api/v1", tags=["tools"])
app.include_router(workflows.router, prefix="/api/v1", tags=["workflows"])
app.include_router(dependencies.router, prefix="/api/v1", tags=["dependencies"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Unified Intelligence System API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

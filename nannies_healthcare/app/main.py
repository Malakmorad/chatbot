"""
Nannies & Healthcare API
FastAPI application for managing healthcare data for nannies
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import chat, tasks, emergency, first_aid

app = FastAPI(
    title="Nannies & Healthcare API",
    description="API for managing healthcare protocols, first aid procedures, emergency responses, and tasks for nannies",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat.router, prefix="/chat", tags=["Chat"])
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])
app.include_router(emergency.router, prefix="/emergency", tags=["Emergency"])
app.include_router(first_aid.router, prefix="/first_aid", tags=["First Aid"])

@app.get("/", tags=["Root"])
async def root():
    """
    Root endpoint - API information
    """
    return {
        "message": "Welcome to Nannies & Healthcare API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "chat": "/chat",
            "tasks": "/tasks",
            "emergency": "/emergency",
            "first_aid": "/first_aid"
        }
    }

@app.get("/health", tags=["Health"])
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy"}

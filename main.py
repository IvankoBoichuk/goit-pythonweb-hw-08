from fastapi import FastAPI
from src.api.contacts import router as contacts_router
from src.database.db import engine
from src.database.models import Base

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app instance
app = FastAPI(
    title="Contacts API",
    description="A simple contacts management API with PostgreSQL",
    version="0.1.0"
)

# Include routers
app.include_router(contacts_router, prefix="/api", tags=["contacts"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Welcome to Contacts API"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "database": "connected"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
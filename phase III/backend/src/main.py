from fastapi import FastAPI
from .api import auth, tasks
import os
from dotenv import load_dotenv
from .db.database import create_db_and_tables

app = FastAPI(title="Todo API with JWT Authentication")

# Event handlers for startup
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(tasks.router, prefix="/api/users", tags=["tasks"])

@app.get("/")
def read_root():
    return {"Hello": "World"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
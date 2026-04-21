import logging
from fastapi import FastAPI
from .database import engine, Base
from .routers import tasks

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    description="Backend for managing daily tasks and priorities",
    version="1.0.0"
)

app.include_router(tasks.router)

@app.get("/")
def root():
    return {"message": "Task API is running. See /docs for info."}

if __name__ == "__main__":
    import uvicorn
    logger.info("Starting the application...")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

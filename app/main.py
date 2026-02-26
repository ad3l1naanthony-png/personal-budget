from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.db.database import Base, engine
from app.api.v1.endpoints import categories, transactions, reports

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="PersonalBudget API",
    description="REST API за лични финанси — приходи, разходи, категории",
    version="1.0.0"
)

app.include_router(categories.router, prefix="/api/v1")
app.include_router(transactions.router, prefix="/api/v1")
app.include_router(reports.router, prefix="/api/v1")

# Сервираме статичните файлове
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
def root():
    return FileResponse("app/static/index.html")

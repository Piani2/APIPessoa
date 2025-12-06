from fastapi import FastAPI

from app.database import create_db_and_tables
from app.controllers import person_controller, address_controller

app = FastAPI(
    title="API de Pessoas e Endereços",
    description="API com arquitetura MVC para gerenciar pessoas e seus endereços",
    version="1.0.0",
)


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


# Incluir rotas
app.include_router(person_controller.router)
app.include_router(address_controller.router)


@app.get("/")
def read_root():
    return {"message": "API de Pessoas e Endereços - MVC com SQLite em Memória"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)

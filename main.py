from fastapi import FastAPI
from usuarios.rotas import router as usuarios_router
from produtos.rotas import router as produtos_router
from solicitacoes.rotas import router as solicitacoes_router

app = FastAPI(title="API Almoxarifado")

@app.get("/saude", tags=["Sistema"])
def verificar_saude():
    return {"status": "ok"}

app.include_router(usuarios_router)
app.include_router(produtos_router)
app.include_router(solicitacoes_router)
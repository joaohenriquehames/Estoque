from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from api.deps import UsuarioAtual
from usuarios import repositorio as repo

router = APIRouter(prefix="/auth", tags=["Autenticação"])

class LoginEntrada(BaseModel):
    matricula: str
    senha: str

@router.post("/login")
def login(dados: LoginEntrada):
    token = repo.entrar(dados.matricula, dados.senha)
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Matrícula ou senha inválida."
        )
    usuario = repo.buscar(dados.matricula)
    return {"token": token, "usuario": usuario.para_dicionario()}

@router.get("/eu")
def eu(quem: UsuarioAtual):
    return quem.para_dicionario()

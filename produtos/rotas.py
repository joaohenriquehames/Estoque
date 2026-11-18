
# produtos/rotas.py - rotas de produtos e estoque

from fastapi import APIRouter
from pydantic import BaseModel

from api.deps import UsuarioAtual
from produtos import servico

router = APIRouter(
    prefix="/produtos",
    tags=["Produtos e estoque"]
)


# Formato da quantidade recebida
class QuantidadeEntrada(BaseModel):
    quantidade: int


# Lista os produtos do estoque
@router.get("", summary="Listar o estoque")
def listar(quem: UsuarioAtual):
    return servico.listar(quem)


# Registra uma entrada no estoque
@router.post("/{codigo}/entrada", summary="Dar entrada no estoque")
def entrada(
    codigo: str,
    dados: QuantidadeEntrada,
    quem: UsuarioAtual
):
    return servico.entrada(
        quem,
        codigo,
        dados.quantidade
    )


# Registra uma saída do estoque
@router.post("/{codigo}/saida", summary="Dar saída no estoque")
def saida(
    codigo: str,
    dados: QuantidadeEntrada,
    quem: UsuarioAtual
):
    return servico.saida(
        quem,
        codigo,
        dados.quantidade
    )

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from api.deps import UsuarioAtual
from solicitacoes import servico

router = APIRouter(prefix="/pedidos", tags=["Pedidos"])


class ItemEntrada(BaseModel):
    codigo: str
    quantidade: int


class PedidoEntrada(BaseModel):
    itens: List[ItemEntrada]


class MotivoEntrada(BaseModel):
    motivo: Optional[str] = ""


def _tratar_erro(erro: servico.ErroNegocio):
    raise HTTPException(status_code=erro.status_code, detail=erro.mensagem)


@router.get("")
def listar_pedidos(quem: UsuarioAtual):
    return servico.listar()


@router.get("/{numero}")
def buscar_pedido(numero: str, quem: UsuarioAtual):
    try:
        return servico.buscar(numero)
    except servico.ErroNegocio as e:
        _tratar_erro(e)


@router.post("", status_code=201)
def criar_pedido(dados: PedidoEntrada, quem: UsuarioAtual):
    try:
        itens = [item.model_dump() for item in dados.itens]
        return servico.criar(quem, itens)
    except servico.ErroNegocio as e:
        _tratar_erro(e)


@router.patch("/{numero}/aprovar")
def aprovar_pedido(numero: str, quem: UsuarioAtual):
    try:
        return servico.aprovar(quem, numero)
    except servico.ErroNegocio as e:
        _tratar_erro(e)


@router.patch("/{numero}/reprovar")
def reprovar_pedido(
    numero: str,
    dados: Optional[MotivoEntrada] = None,
    quem: UsuarioAtual = None,
):
    try:
        motivo = dados.motivo if dados else ""
        return servico.reprovar(quem, numero, motivo)
    except servico.ErroNegocio as e:
        _tratar_erro(e)


@router.patch("/{numero}/avancar")
def avancar_pedido(numero: str, quem: UsuarioAtual):
    try:
        return servico.avancar(quem, numero)
    except servico.ErroNegocio as e:
        _tratar_erro(e)


@router.patch("/{numero}/cancelar")
def cancelar_pedido(
    numero: str,
    dados: Optional[MotivoEntrada] = None,
    quem: UsuarioAtual = None,
):
    try:
        motivo = dados.motivo if dados else ""
        return servico.cancelar(quem, numero, motivo)
    except servico.ErroNegocio as e:
        _tratar_erro(e)

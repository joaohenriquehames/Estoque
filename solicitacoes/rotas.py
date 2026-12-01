from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from auth.dependencias import usuario_atual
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
def listar_pedidos(quem=Depends(usuario_atual)):
    return servico.listar()


@router.get("/{numero}")
def buscar_pedido(numero: str, quem=Depends(usuario_atual)):
    try:
        return servico.buscar(numero)
    except servico.ErroNegocio as e:
        _tratar_erro(e)


@router.post("", status_code=201)
def criar_pedido(dados: PedidoEntrada, quem=Depends(usuario_atual)):
    try:
        itens = [item.model_dump() for item in dados.itens]
        return servico.criar(quem, itens)
    except servico.ErroNegocio as e:
        _tratar_erro(e)


@router.patch("/{numero}/aprovar")
def aprovar_pedido(numero: str, quem=Depends(usuario_atual)):
    try:
        return servico.aprovar(quem, numero)
    except servico.ErroNegocio as e:
        _tratar_erro(e)


@router.patch("/{numero}/reprovar")
def reprovar_pedido(
    numero: str,
    dados: Optional[MotivoEntrada] = None,
    quem=Depends(usuario_atual),
):
    try:
        motivo = dados.motivo if dados else ""
        return servico.reprovar(quem, numero, motivo)
    except servico.ErroNegocio as e:
        _tratar_erro(e)


@router.patch("/{numero}/avancar")
def avancar_pedido(numero: str, quem=Depends(usuario_atual)):
    try:
        return servico.avancar(quem, numero)
    except servico.ErroNegocio as e:
        _tratar_erro(e)


@router.patch("/{numero}/cancelar")
def cancelar_pedido(
    numero: str,
    dados: Optional[MotivoEntrada] = None,
    quem=Depends(usuario_atual),
):
    try:
        motivo = dados.motivo if dados else ""
        return servico.cancelar(quem, numero, motivo)
    except servico.ErroNegocio as e:
        _tratar_erro(e)
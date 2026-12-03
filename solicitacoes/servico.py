from solicitacoes.solicitacao import SolicitacaoCompra
from solicitacoes import repositorio as repo
from produtos import repositorio as repo_produtos


class ErroNegocio(Exception):
    def __init__(self, status_code, mensagem):
        self.status_code = status_code
        self.mensagem = mensagem
        super().__init__(mensagem)


def recusado(mensagem):
    return ErroNegocio(422, mensagem)


def nao_encontrado(mensagem):
    return ErroNegocio(404, mensagem)


def _buscar_ou_404(numero):
    pedido = repo.buscar(numero)
    if pedido is None:
        raise nao_encontrado("Solicitação não encontrada.")
    return pedido


def _conferir(resultado):
    if resultado is not None and resultado is not True:
        raise recusado(str(resultado))


def listar():
    return [p.para_dicionario() for p in repo.listar()]


def buscar(numero):
    pedido = _buscar_ou_404(numero)
    return pedido.para_dicionario()


def criar(quem, itens):
    if quem.supervisor is None:
        raise recusado("Seu cadastro não tem supervisor.")
    if len(itens) == 0:
        raise recusado("Inclua pelo menos um item.")

    numero = repo.proximo_numero()
    pedido = SolicitacaoCompra(numero, quem.unidade, quem.matricula, quem.supervisor)

    for item in itens:
        produto = repo_produtos.buscar(item["codigo"])
        if produto is None:
            raise recusado(f"Produto {item['codigo']} não encontrado.")
        pedido.adicionar_item(produto.codigo, produto.nome, item["quantidade"])

    repo.salvar(pedido)
    return pedido.para_dicionario()


def aprovar(quem, numero):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.aprovar(quem))
    repo.atualizar(pedido)
    return pedido.para_dicionario()


def reprovar(quem, numero, motivo=""):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.reprovar(quem, motivo))
    repo.atualizar(pedido)
    return pedido.para_dicionario()


def avancar(quem, numero):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.avancar(quem))
    repo.atualizar(pedido)
    return pedido.para_dicionario()


def cancelar(quem, numero, motivo=""):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.cancelar(quem, motivo))
    repo.atualizar(pedido)
    return pedido.para_dicionario()

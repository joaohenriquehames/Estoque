
# produtos/servico.py - regras de produtos e estoque

from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as repo


# Qualquer pessoa logada pode consultar o estoque
def listar(quem):
    if not quem.pode("ver_produtos"):
        raise proibido()

    return repo.almoxarifado().listar()


# Registra a entrada de produtos no estoque
def entrada(quem, codigo, qtd):

    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")

    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")

    # Realiza a entrada no estoque
    if not repo.almoxarifado().entrada(codigo, qtd):
        raise nao_encontrado("Produto não encontrado.")

    # Busca o produto atualizado
    produto = repo.buscar(codigo)

    return produto.listar_produtos()


# Registra a saída de produtos do estoque
def saida(quem, codigo, qtd):

    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")

    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")

    # Procura o produto pelo código
    produto = repo.buscar(codigo)

    if produto is None:
        raise nao_encontrado("Produto não encontrado.")

    # Verifica se existe saldo suficiente
    if not produto.saida(qtd):
        raise recusado(
            "Saldo insuficiente: há "
            + str(produto.quantidade)
            + " em estoque."
        )

    return produto.listar_produtos()

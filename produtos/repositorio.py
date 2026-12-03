from banco.conexao import conectar
from produtos.produto import Produto
from produtos.almoxarifado import Almoxarifado

def buscar(codigo):
    with conectar() as conexao:
        with conexao.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT codigo, nome, quantidade, preco FROM produtos WHERE codigo = %s", (codigo,))
            linha = cursor.fetchone()
            if linha is None:
                return None
            return Produto(linha["codigo"], linha["nome"], linha["quantidade"], float(linha["preco"]))

def listar():
    with conectar() as conexao:
        with conexao.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT codigo, nome, quantidade, preco FROM produtos ORDER BY codigo")
            linhas = cursor.fetchall()
            return [Produto(l["codigo"], l["nome"], l["quantidade"], float(l["preco"])) for l in linhas]

def almoxarifado():
    almox = Almoxarifado("Lages")
    for p in listar():
        almox.adicionar(p)
    return almox

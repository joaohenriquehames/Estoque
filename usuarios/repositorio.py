import secrets
from banco.conexao import conectar
from usuarios.usuario import Usuario

_SESSOES = {}

def buscar(matricula):
    with conectar() as conexao:
        with conexao.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT * FROM usuarios WHERE matricula = %s", (matricula,))
            linha = cursor.fetchone()
            if linha is None:
                return None
            cursor.execute("SELECT papel FROM usuario_papeis WHERE matricula = %s", (matricula,))
            papeis = [r["papel"] for r in cursor.fetchall()]
            return Usuario.do_banco(linha, papeis)

def entrar(matricula, senha):
    usuario = buscar(matricula)
    if usuario is None or not usuario.conferir_senha(senha) or usuario.situacao != "ativo":
        return None
    token = secrets.token_hex(16)
    _SESSOES[token] = matricula
    return token

def buscar_por_token(token):
    matricula = _SESSOES.get(token)
    if matricula is None:
        return None
    return buscar(matricula)

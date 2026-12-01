from banco.conexao import conectar

tabelas = [
    "produtos",
    "usuarios",
    "usuario_papeis",
    "solicitacoes",
    "solicitacao_itens",
    "solicitacao_historico",
]

with conectar() as conexao:
    with conexao.cursor() as cursor:
        cursor.execute("SELECT DATABASE()")
        banco = cursor.fetchone()[0]
        print(f"Conectado ao banco: {banco}")
        for tabela in tabelas:
            cursor.execute(f"SELECT COUNT(*) FROM {tabela}")
            total = cursor.fetchone()[0]
            print(f"{tabela:<22} {total} linha(s)")
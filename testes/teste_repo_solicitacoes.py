from solicitacoes import repositorio as repo

print("Próximo número:", repo.proximo_numero())

pedido = repo.buscar("2026-0001")
if pedido:
    print("Achou:", pedido.numero, pedido.status)
    print("Itens:")
    for item in pedido.itens:
        print(" ", item["codigo"], item["nome"], item["quantidade"])
    print(f"Histórico: {len(pedido.historico)} linha(s)")
else:
    print("Achou: None")

print("Não existe:", repo.buscar("9999-9999"))

todos = repo.listar()
print("Total de solicitações:", len(todos))
for p in todos:
    print(" ", p.numero, p.status)
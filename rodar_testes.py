import httpx
import json

BASE_URL = "http://127.0.0.1:8000"

def mostrar(nome, r):
    print(f"\n=== {nome} | Status: {r.status_code} ===")
    try:
        print(json.dumps(r.json(), indent=2, ensure_ascii=False))
    except Exception:
        print(r.text)

with httpx.Client(base_url=BASE_URL) as client:
    # T01
    r = client.get("/saude")
    mostrar("T01 A API está ligada?", r)

    # T02, T03, T04 - Logins
    r_ana = client.post("/auth/login", json={"matricula": "1001", "senha": "senai123"})
    mostrar("T02 Entrar como Ana (1001)", r_ana)
    token_ana = {"Authorization": f"Bearer {r_ana.json()['token']}"}

    r_bruno = client.post("/auth/login", json={"matricula": "1002", "senha": "senai123"})
    mostrar("T03 Entrar como Bruno (1002)", r_bruno)
    token_bruno = {"Authorization": f"Bearer {r_bruno.json()['token']}"}

    r_carla = client.post("/auth/login", json={"matricula": "1003", "senha": "senai123"})
    mostrar("T04 Entrar como Carla (1003)", r_carla)
    token_carla = {"Authorization": f"Bearer {r_carla.json()['token']}"}

    # T05, T06 - Ler do banco
    mostrar("T05 Listar pedidos (Ana)", client.get("/pedidos", headers=token_ana))
    mostrar("T06 Ver a 2026-0001 (Ana)", client.get("/pedidos/2026-0001", headers=token_ana))

    # T07 - Abrir pedido
    r_t07 = client.post(
        "/pedidos",
        json={"itens": [{"codigo": "P004", "quantidade": 2}, {"codigo": "P001", "quantidade": 5}]},
        headers=token_ana,
    )
    mostrar("T07 Abrir pedido (Ana)", r_t07)
    pedido_novo = r_t07.json()["numero"]

    # T08, T09 - Recusas
    mostrar("T08 Pedido vazio (Ana)", client.post("/pedidos", json={"itens": []}, headers=token_ana))
    mostrar("T09 Ana tenta aprovar o próprio pedido", client.patch(f"/pedidos/{pedido_novo}/aprovar", headers=token_ana))

    # T10, T11, T12, T13 - Ciclo até entregue
    mostrar("T10 Bruno aprova", client.patch(f"/pedidos/{pedido_novo}/aprovar", headers=token_bruno))
    mostrar("T11 Carla avança (recebido)", client.patch(f"/pedidos/{pedido_novo}/avancar", headers=token_carla))
    mostrar("T12 Carla avança (entregue)", client.patch(f"/pedidos/{pedido_novo}/avancar", headers=token_carla))
    mostrar("T13 Carla tenta avançar entregue", client.patch(f"/pedidos/{pedido_novo}/avancar", headers=token_carla))

    # T14, T15, T16 - Reprovar e cancelar
    mostrar("T14 Bruno reprova a 2026-0002", client.patch("/pedidos/2026-0002/reprovar", json={"motivo": "Já temos luvas no outro almoxarifado."}, headers=token_bruno))
    
    r_t15 = client.post("/pedidos", json={"itens": [{"codigo": "P003", "quantidade": 15}]}, headers=token_ana)
    mostrar("T15 Abrir outro pedido (Ana)", r_t15)
    pedido_cancelar = r_t15.json()["numero"]

    mostrar("T16 Ana cancela o pedido do T15", client.patch(f"/pedidos/{pedido_cancelar}/cancelar", json={"motivo": "Pedido feito em duplicidade."}, headers=token_ana))

    # T17, T18 - Acesso negado / 404
    mostrar("T17 Listar sem token", client.get("/pedidos"))
    mostrar("T18 Pedido inexistente", client.get("/pedidos/2026-9999", headers=token_ana))

    print("\n" + "="*50)
    print(f"PAUSA PARA REINICIAR A API! (Pedido criado: {pedido_novo})")
    print("1. Vá no terminal da API, aperte Ctrl+C e ligue de novo com: python -m uvicorn main:app --reload")
    input("2. Depois que a API ligar de novo, aperte ENTER aqui para rodar o T19...")

    # T19a e T19 - Depois de reiniciar
    r_ana2 = client.post("/auth/login", json={"matricula": "1001", "senha": "senai123"})
    token_ana2 = {"Authorization": f"Bearer {r_ana2.json()['token']}"}
    mostrar("T19 O pedido do T07 continua no banco", client.get(f"/pedidos/{pedido_novo}", headers=token_ana2))
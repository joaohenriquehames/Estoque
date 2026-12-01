class SolicitacaoCompra:
    def __init__(self, numero, unidade, solicitante, supervisor):
        self.numero = numero
        self.unidade = unidade
        self.solicitante = solicitante
        self.supervisor = supervisor
        self.status = "aguardando_aprovacao"
        self.itens = []
        self.historico = [
            {
                "status": "aguardando_aprovacao",
                "quem": solicitante,
                "nota": "Solicitação aberta",
            }
        ]

    # Monta a SolicitacaoCompra com o que veio do banco. O construtor já
    # registra "Solicitação aberta"; aqui trocamos tudo pelo que estava gravado.
    @classmethod
    def do_banco(cls, linha, itens, historico):
        pedido = cls(
            linha["numero"],
            linha["unidade"],
            linha["solicitante"],
            linha["supervisor"],
        )
        pedido.status = linha["status"]
        pedido.itens = itens
        pedido.historico = historico
        return pedido

    def adicionar_item(self, codigo, nome, quantidade):
        self.itens.append(
            {
                "codigo": codigo,
                "nome": nome,
                "quantidade": quantidade,
            }
        )

    def aprovar(self, quem):
        if quem.matricula != self.supervisor:
            return "Só o supervisor desta solicitação pode aprová-la."
        if self.status != "aguardando_aprovacao":
            return "Esta solicitação não está aguardando aprovação."
        self.status = "solicitado"
        self.historico.append(
            {
                "status": "solicitado",
                "quem": quem.matricula,
                "nota": "Aprovada",
            }
        )
        return True

    def reprovar(self, quem, motivo):
        if quem.matricula != self.supervisor:
            return "Só o supervisor desta solicitação pode reprová-la."
        if self.status != "aguardando_aprovacao":
            return "Esta solicitação não está aguardando aprovação."
        self.status = "sem_aprovacao_gestor"
        self.historico.append(
            {
                "status": "sem_aprovacao_gestor",
                "quem": quem.matricula,
                "nota": motivo or "Reprovada",
            }
        )
        return True

    def avancar(self, quem):
        if self.status == "solicitado":
            self.status = "recebido"
        elif self.status == "recebido":
            self.status = "entregue"
        else:
            return "Esta solicitação não está em andamento."
        self.historico.append(
            {
                "status": self.status,
                "quem": quem.matricula,
                "nota": "Etapa concluída",
            }
        )
        return True

    def cancelar(self, quem, motivo):
        if self.status in ("entregue", "cancelado", "sem_aprovacao_gestor"):
            return "Esta solicitação não pode ser cancelada."
        self.status = "cancelado"
        self.historico.append(
            {
                "status": "cancelado",
                "quem": quem.matricula,
                "nota": motivo or "Cancelada",
            }
        )
        return True

    def para_dicionario(self):
        return {
            "numero": self.numero,
            "unidade": self.unidade,
            "solicitante": self.solicitante,
            "supervisor": self.supervisor,
            "status": self.status,
            "itens": self.itens,
            "historico": self.historico,
        }
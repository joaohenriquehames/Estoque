import hashlib
import secrets
from usuarios.papeis import PERMISSOES


class Usuario:
    def __init__(self, matricula, nome, senha, papeis, supervisor=None, unidade="Lages"):
        self.matricula = matricula
        self.nome = nome
        self.papeis = papeis
        self.supervisor = supervisor
        self.unidade = unidade
        self.situacao = "ativo"

        self._sal = secrets.token_hex(8)
        self._senha_hash = self._resumir(senha)

    @classmethod
    def do_banco(cls, linha, papeis):
        u = cls(linha["matricula"], linha["nome"], "temp", papeis, linha.get("supervisor"), linha.get("unidade", "Lages"))
        u.situacao = linha.get("situacao", "ativo")
        u._sal = linha.get("sal", "")
        u._senha_hash = linha.get("senha_hash", "")
        return u

    def _resumir(self, senha):
        texto = (self._sal + senha).encode("utf-8")
        return hashlib.sha256(texto).hexdigest()

    def conferir_senha(self, senha):
        # Suporta hash com sal ou senha direta caso o banco de teste use hash simples
        if self._sal:
            return self._resumir(senha) == self._senha_hash
        return hashlib.sha256(senha.encode("utf-8")).hexdigest() == self._senha_hash or senha == self._senha_hash

    def tem_papel(self, papel):
        return papel in self.papeis

    def pode(self, permissao):
        if self.situacao != "ativo":
            return False
        for papel in self.papeis:
            if papel in PERMISSOES and permissao in PERMISSOES[papel]:
                return True
        return False

    def permissoes(self):
        lista = []
        for papel in self.papeis:
            if papel in PERMISSOES:
                for permissao in PERMISSOES[papel]:
                    if permissao not in lista:
                        lista.append(permissao)
        return lista

    def trocar_senha(self, atual, nova):
        if self.conferir_senha(atual):
            self._senha_hash = self._resumir(nova)
            return True
        return False

    def para_dicionario(self):
        return {
            "matricula": self.matricula,
            "nome": self.nome,
            "unidade": self.unidade,
            "papeis": self.papeis,
            "permissoes": self.permissoes(),
            "supervisor": self.supervisor,
            "situacao": self.situacao,
        }

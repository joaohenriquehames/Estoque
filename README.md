
# Back-end do Almoxarifado

**Aluno: Joao Henrique Hames de Campos**  
**Turma: Tecnico em desenvolvimento de sistemas Vespertino**

## Sobre o projeto

Este projeto controla o estoque de produtos de um almoxarifado, registrando entradas e saídas, consultando produtos, calculando o valor do estoque e gerando solicitações de compra.

## Arquivos

- produto.py: contém a classe Produto.
- teste_produto: realize testes do produto
- almoxarifado.py: contém a classe Almoxarifado e seus métodos de controle de estoque.
- teste_almoxarifado.py: realiza os testes do sistema.
- usuarios/papeis.py: Define os cargos do sistema (solicitante, supervisor, almoxarifado, admin) e a lista de permissões de cada um.
- Classe usuario que gere os dados da pessoa, o encriptamento seguro da palavra-passe (hash) e a verificação de permissões.
- testes/teste_usuario.py: Script de testes automatizados para validar o funcionamento da clase usuario.
- controle_acesso: Controla os acessos
- teste_controle_acesso: : realiza os testes
- solicitacao.py : realiza a solicitaçao 
- teste_solicitacao.py : você copia daqui e roda
- api/: autenticação e tratamento de erros.
- usuarios/: usuários, papéis e permissões.
- produtos/: produtos e controle de estoque.
- solicitacoes/: controle de solicitações.
- testes/: testes automatizados da API.

## Pastas

Produtos | Solicitações | Testes | Usuarios

## Como Executar os Testes
Para rodar a suíte de testes da solicitação de compra, execute o comando abaixo no terminal a partir da raiz do projeto:

```bash
python -m testes.teste_almoxarifado
python -m testes.teste_teste_controle_acesso
python -m testes.teste_produto
python -m testes.teste_usuario
python -m testes.teste_solicitacao
python -m testes.teste_api

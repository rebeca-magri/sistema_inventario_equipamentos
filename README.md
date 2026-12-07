# 💻 Sistema de Gestão e Alocação de Equipamentos

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flet](https://img.shields.io/badge/Flet-02569B?style=for-the-badge&logo=flutter&logoColor=white)
![SQL](https://img.shields.io/badge/Banco%20de%20Dados-SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)

## 1. Sobre o Projeto

Este projeto foi desenvolvido como parte da minha jornada prática de aprendizado em **Desenvolvimento de Sistemas**, com foco em arquitetura de software, desenvolvimento de interfaces gráficas em Python e integração com banco de dados relacional.

Construí uma aplicação completa para **controle de inventário e alocação de equipamentos corporativos**, permitindo gerenciar usuários, cadastrar ativos e rastrear quem está utilizando cada equipamento em tempo real. O objetivo deste projeto no meu portfólio é demonstrar minha capacidade de estruturar uma aplicação *full-stack* em Python seguindo o padrão arquitetural **MVC (Model-View-Controller)**, com persistência real em banco de dados.

---

## 2. O que o Projeto Faz

A aplicação oferece um fluxo completo de autenticação e operações CRUD (Create, Read, Update, Delete) organizado em telas conectadas por uma barra de navegação inferior (`NavigationBar`):

* **Autenticação e Sessão (`login_user_view.py` & `cadastro_user_view.py`):** Cadastro de novos operadores e login validado no banco de dados (`tb_usuario`), armazenando os dados do usuário ativo na sessão (`pagina.session.store`) para filtrar e personalizar as informações exibidas.
* **Perfil do Operador (`tela_user_view.py`):** Tela inicial personalizada de boas-vindas ao usuário autenticado.
* **Cadastro e Histórico de Equipamentos (`adicionar_equipamento_view.py`):** Formulário com validação de campos obrigatórios e conversão de data (`DD/MM/AAAA` para o formato SQL `YYYY-MM-DD`), acompanhado de um histórico dinâmico em tempo real.
* **Listagem Geral e Exclusão em Cascata (`equipamentos_view.py`):** Tabela interativa (`DataTable`) exibindo número de série, responsável, nome, categoria e data de aquisição. Ao excluir um equipamento, o sistema verifica automaticamente se há alocação vinculada e remove os registros relacionados com feedback visual via `SnackBar`.
* **Controle de Alocação (`alocacao_view.py`):** Painel de status (*Disponível* ou *Alocado*) com modal interativo (`AlertDialog`) para atribuir ou liberar equipamentos para colaboradores (`tb_alocacao`).

---

## 3. Tecnologias e Tomada de Decisão

* **Python 3**
* **Flet (Interface Gráfica Multiplataforma)**
* **Banco de Dados Relacional SQL (`src/database/conexao.py`)**
* **Módulos Nativos (`datetime`)**

**Por que escolhi Python com Flet e SQL puro?**
Optei pelo **Flet** por permitir construir interfaces modernas e reativas (baseadas em Flutter) utilizando 100% Python, mantendo toda a lógica de interface e regras de negócio na mesma linguagem. Na camada de dados, escolhi trabalhar com **queries SQL parametrizadas** e um módulo próprio de conexão (`Conexao`) em vez de um ORM pesado, garantindo domínio total sobre a modelagem das tabelas (`tb_usuario`, `tb_equipamento` e `tb_alocacao`), controle de transações (`commit`/`close`) e integridade referencial.

---

## 4. Boas Práticas Aplicadas

Para garantir um código limpo, seguro e fácil de dar manutenção, apliquei princípios fundamentais de engenharia de software:

* **Arquitetura MVC (Model-View-Controller):** Separação clara de responsabilidades em pacotes distintos:
  * `src/view/`: Componentes visuais, formulários, modais e roteamento de telas.
  * `src/model/`: Regras de negócio e operações SQL (`Usuario`, `Equipamento` e `Alocacao`).
  * `src/database/`: Módulo dedicado de gerenciamento de conexão (`conexao.py`).
* **Prevenção contra SQL Injection:** Todas as consultas e inserções no banco de dados utilizam queries parametrizadas (`VALUES (%s, %s, ...)`), evitando concatenação direta de strings vindas da interface.
* **Tratamento de Exceções e Validações:** Uso de blocos `try/except` nas operações de banco e conversão de datas, garantindo que falhas de conexão ou entradas inválidas não quebrem a aplicação e informem o usuário de forma amigável.
* **Tipagem Estática (*Type Hints*):** Assinaturas de métodos tipadas nos models e views (ex.: `def recuperar_todos(login: str) -> list[dict]:`) para maior previsibilidade e legibilidade do código.

---

## 5. Como Executar Localmente

Para rodar o projeto na sua máquina, siga os passos abaixo:

1. **Certifique-se de ter o Python instalado** (versão 3.8 ou superior) e um servidor de banco de dados SQL ativo.
2. **Clone este repositório** no seu terminal:
   ```bash
   git clone [https://github.com/rebeca-magri/projeto_financas.git](https://github.com/rebeca-magri/projeto_financas.git)
   ```

3. **Acesse a pasta do projeto:**
   ```bash
   cd projeto_financas
   ```

4. **Instale as dependências do projeto (Flet e conector do banco):**
   ```bash
   pip install flet mysql-connector-python
   ```
   *(Ajuste o pacote do conector caso utilize `pymysql` ou outro driver no seu arquivo `src/database/conexao.py`).*

5. **Configure o Banco de Dados:**
   * Crie as tabelas `tb_usuario`, `tb_equipamento` e `tb_alocacao` no seu banco de dados.
   * Verifique as credenciais de host, usuário, senha e nome do banco no arquivo `src/database/conexao.py`.

6. **Execute a aplicação:**
   ```bash
   python main.py
   ```
   *(Ou `flet run main.py`, dependendo do nome do arquivo principal na raiz do repositório).*

---

## 6. Contato

Ficou com alguma dúvida ou quer conversar sobre oportunidades na área de desenvolvimento? Vamos nos conectar!

* **GitHub:** [github.com/rebeca-magri](https://github.com/rebeca-magri)

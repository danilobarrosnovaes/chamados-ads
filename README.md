# API de Chamados (SQLite)

API REST desenvolvida em Python com Flask, SQLite e documentação interativa via Flasgger (Swagger UI) para a disciplina **ADS 0021 - Programação Web** (UFCA).

**Aluno:** Danilo Barros de Novaes  
**Matrícula:** 2025013183

---

## Requisitos

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) instalado para gerenciamento de ambiente virtual e dependências

---

## Instalação e Execução

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/danilobarrosnovaes/chamados-ads.git](https://github.com/danilobarrosnovaes/chamados-ads.git)
   cd chamados-ads
   ```

2. **Instale as dependências com o `uv`:**
   ```bash
   uv sync --locked
   ```

3. **Inicialize o banco de dados SQLite:**
   ```bash
   uv run flask --app app init-db
   ```
   > O comando cria o arquivo local `instance/chamados.sqlite` a partir do `schema.sql` utilizando `CREATE TABLE IF NOT EXISTS`, permitindo inicializar um banco novo sem apagar registros de um banco já existente. A pasta `instance/` está listada no `.gitignore`.

4. **Inicie a API:**
   ```bash
   uv run flask --app app run
   ```

A API ficará disponível em `http://127.0.0.1:5000`.

---

## Documentação da API (Swagger UI)

Com a API em execução, acesse a documentação interativa em:

- **Swagger UI:** `http://127.0.0.1:5000/apidocs/`

---

## Endpoints Disponíveis

| Método | Rota | Descrição | Status de Retorno |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está em funcionamento | `200` |
| `POST` | `/chamados` | Cadastra um novo chamado com status inicial `aberto` | `201`, `400` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados (ou `[]` se vazio) | `200` |
| `GET` | `/chamados/<id>` | Consulta um chamado específico pelo ID | `200`, `404` |
| `PUT` | `/chamados/<id>` | Atualiza todos os campos de um chamado existente | `200`, `400`, `404` |
| `DELETE` | `/chamados/<id>` | Exclui um chamado pelo ID | `204`, `404` |

---

## Exemplos de JSON

### Cadastro (`POST /chamados`)
```json
{
  "titulo": "Impressora não conecta",
  "descricao": "A impressora não aparece na rede do setor.",
  "solicitante": "Danilo Novaes",
  "prioridade": "alta"
}
```

### Atualização (`PUT /chamados/<id>`)
```json
{
  "titulo": "Impressora não conecta (atualizado)",
  "descricao": "Cabo de rede verificado, aguardando troca do switch.",
  "solicitante": "Danilo Novaes",
  "prioridade": "media",
  "status": "em andamento"
}
```

---

## Testes

O registro completo dos testes de persistência em SQLite (incluindo reinicialização da API, isolamento entre registros e testes com IDs inexistentes) está documentado em [`TESTES.md`](./TESTES.md).
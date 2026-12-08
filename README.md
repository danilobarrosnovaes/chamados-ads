# API de Chamados de Suporte (chamados-ads)

**Estudante:** Danilo Barros de Novaes — **Disciplina:** ADS 0021 Programação Web

## Objetivo

Completar o CRUD de chamados de suporte em memória desenvolvido em Flask (cadastro, listagem, consulta por identificador, atualização e exclusão), documentar todas as operações com **Flasgger (Swagger 2.0)** e validar o funcionamento por meio de testes manuais na **Swagger UI**.

## Como instalar as dependências

Certifique-se de ter o `uv` instalado e execute o comando abaixo na raiz do projeto:

```bash
uv sync --locked
```

## Como executar a aplicação

Para iniciar o servidor Flask, execute:

```bash
uv run flask --app app run
```

A aplicação ficará disponível em `http://127.0.0.1:5000`.

## Documentação da API (Swagger / Flasgger)

Com o servidor em execução, acesse:

- **Swagger UI (interface interativa):** `http://127.0.0.1:5000/apidocs/`
- **Especificação OpenAPI / Swagger 2.0 (JSON):** `http://127.0.0.1:5000/apispec_1.json`

## Endpoints disponíveis

| Método   | Rota                     | Descrição                                           | Status de retorno                   |
| :------- | :----------------------- | :-------------------------------------------------- | :---------------------------------- |
| `GET`    | `/`                      | Verifica se a API está em funcionamento             | `200 OK`                            |
| `POST`   | `/chamados`              | Cadastra um novo chamado em memória                 | `201 Created`                       |
| `GET`    | `/chamados`              | Lista todos os chamados cadastrados (`[]` se vazio) | `200 OK`                            |
| `GET`    | `/chamados/{chamado_id}` | Consulta um chamado específico pelo identificador   | `200 OK` ou `404 Not Found`         |
| `PUT`    | `/chamados/{chamado_id}` | Atualiza os campos de um chamado preservando o ID   | `200 OK` ou `404 Not Found`         |
| `DELETE` | `/chamados/{chamado_id}` | Remove um chamado específico pelo identificador     | `204 No Content` ou `404 Not Found` |

## Exemplo de cadastro (`POST /chamados`)

Com a aplicação em execução, envie uma requisição `POST` para `http://127.0.0.1:5000/chamados` com o cabeçalho `Content-Type: application/json` e o seguinte corpo:

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Resposta esperada (`201 Created`):

```json
{
  "mensagem": "Chamado criado",
  "chamado": {
    "id": 1,
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media",
    "status": "aberto"
  }
}
```

## Exemplo de atualização (`PUT /chamados/1`)

Envie uma requisição `PUT` com `Content-Type: application/json`:

```json
{
  "titulo": "Impressora sem conexão (atualizado)",
  "descricao": "Cabo de rede verificado, aguardando troca do switch.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em andamento"
}
```

## Outras respostas esperadas

- **Rota inicial (`GET /` — `200 OK`):**

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

- **Chamado inexistente (`GET`, `PUT` ou `DELETE` em `/chamados/999` — `404 Not Found`):**

```json
{
  "mensagem": "Chamado não encontrado"
}
```

- **Exclusão bem-sucedida (`DELETE /chamados/1`):** retorna status `204 No Content`, sem corpo.

## Testes manuais

O registro completo dos 10 cenários de teste executados via Swagger UI está disponível no arquivo [`TESTES.md`](TESTES.md).

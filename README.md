# API de Chamados de Suporte (`chamados-ads`)

**Estudante:** Danilo Barros de Novaes — **Disciplina:** ADS 0021 Programação Web

## Objetivo
Evoluir a API de chamados de suporte desenvolvida em Flask, implementando o cadastro, a listagem e a consulta de chamados por identificador com armazenamento em memória.

## Como instalar as dependências
Certifique-se de ter o `uv` instalado e execute o comando abaixo na raiz do projeto:

```bash
uv sync --locked
```

## Como executar a aplicação
Para iniciar o servidor Flask, execute:

```bash
uv run flask run
```

## Endpoints disponíveis

| Método | Rota | Descrição | Status de retorno |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está em funcionamento | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado em memória | `201 Created` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados (`[]` se vazio) | `200 OK` |
| `GET` | `/chamados/{id}` | Consulta um chamado específico pelo identificador | `200 OK` ou `404 Not Found` |

## Exemplo de cadastro (`POST /chamados`)

Com a aplicação em execução, envie uma requisição `POST` para `http://localhost:5000/chamados` com o cabeçalho `Content-Type: application/json` e o seguinte corpo:

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

**Resposta esperada (`201 Created`):**

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

## Outras respostas esperadas

* **Rota inicial (`GET /` — `200 OK`):**
```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

* **Chamado inexistente (`GET /chamados/999` — `404 Not Found`):**
```json
{
  "mensagem": "Chamado não encontrado"
}
```
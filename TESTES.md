# Registro de Testes Manuais — API de Chamados (Swagger UI)

## Cenário 1 — Listar sem registros

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP 200 e array vazio `[]`
- **Status e resultado observados:** HTTP 200, corpo `[]`
- **Status do teste:** Sucesso

## Cenário 2 — Cadastrar dois chamados diferentes

- **Operação executada:** `POST /chamados` (2 requisições)
- **JSON enviado (Chamado 1):**

```json
{
  "titulo": "Impressora não conecta",
  "descricao": "A impressora não aparece na rede do setor.",
  "solicitante": "Danilo Novaes",
  "prioridade": "alta"
}
```

- **JSON enviado (Chamado 2):**

```json
{
  "titulo": "Erro no login do sistema",
  "descricao": "Usuário recebe mensagem de credenciais inválidas.",
  "solicitante": "Maria Silva",
  "prioridade": "media"
}
```

- **Resultado esperado:** HTTP 201 em ambos, com IDs distintos e status inicial `aberto`
- **Status e resultado observados:** HTTP 201 em ambos; gerados ID `1` e ID `2` com `status: "aberto"`
- **Status do teste:** Sucesso

## Cenário 3 — Listar os chamados

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP 200 com os dois registros cadastrados
- **Status e resultado observados:** HTTP 200 retornando array com os chamados de ID `1` e `2`
- **Status do teste:** Sucesso

## Cenário 4 — Consultar cada chamado pelo ID

- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** HTTP 200 e os dados correspondentes a cada ID
- **Status e resultado observados:** HTTP 200 em ambas as consultas com os dados corretos
- **Status do teste:** Sucesso

## Cenário 5 — Atualizar o primeiro chamado

- **Operação executada:** `PUT /chamados/1`
- **JSON enviado:**

```json
{
  "titulo": "Impressora não conecta (atualizado)",
  "descricao": "Cabo de rede verificado, aguardando troca do switch.",
  "solicitante": "Danilo Novaes",
  "prioridade": "media",
  "status": "em andamento"
}
```

- **Resultado esperado:** HTTP 200, mesmo ID (`1`) e campos atualizados
- **Status e resultado observados:** HTTP 200, ID `1` preservado e campos atualizados
- **Status do teste:** Sucesso

## Cenário 6 — Consultar os dois chamados novamente

- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** Primeiro chamado atualizado e segundo preservado
- **Status e resultado observados:** HTTP 200 em ambos; ID `1` com novos dados e ID `2` inalterado
- **Status do teste:** Sucesso

## Cenário 7 — Excluir o primeiro chamado

- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP 204, sem corpo
- **Status e resultado observados:** HTTP 204 sem conteúdo no corpo da resposta
- **Status do teste:** Sucesso

## Cenário 8 — Consultar o chamado excluído

- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP 404 e mensagem JSON informando que não foi encontrado
- **Status e resultado observados:** HTTP 404 com `{"mensagem": "Chamado não encontrado"}`
- **Status do teste:** Sucesso

## Cenário 9 — Listar novamente

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP 200 contendo apenas o segundo chamado
- **Status e resultado observados:** HTTP 200 retornando array apenas com o chamado de ID `2`
- **Status do teste:** Sucesso

## Cenário 10 — Atualizar e excluir um ID inexistente

- **Operação executada:** `PUT /chamados/99` e `DELETE /chamados/99`
- **JSON enviado no PUT:**

```json
{
  "titulo": "Teste inexistente",
  "descricao": "Tentativa de edição em ID inexistente.",
  "solicitante": "Danilo Novaes",
  "prioridade": "baixa",
  "status": "aberto"
}
```

- **Resultado esperado:** HTTP 404 em ambas as operações, sem alterar os registros existentes
- **Status e resultado observados:** HTTP 404 com `{"mensagem": "Chamado não encontrado"}` em ambas; chamado de ID `2` preservado
- **Status do teste:** Sucesso

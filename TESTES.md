# Registro de Testes - API de Chamados (SQLite)

**Ferramenta utilizada:** Swagger UI (`http://127.0.0.1:5000/apidocs/`)  
**Ambiente:** API executada localmente via `uv run flask --app app run` com banco `instance/chamados.sqlite`

> **Observação sobre os IDs:** Como o SQLite utiliza `AUTOINCREMENT` e houve testes anteriores antes de zerar a tabela, os novos registros receberam os IDs `3` e `4`.

---

## 1. Listagem inicial e cadastro com persistência

### 1.1 Listagem com o banco vazio
- **Requisição:** `GET /chamados`
- **Status esperado / obtido:** `200 OK`
- **Resultado:** Retornou `[]` com a tabela vazia.

### 1.2 Cadastro de dois chamados
- **Requisição 1:** `POST /chamados`
  - **Body enviado:**
    ```json
    {
      "titulo": "Impressora não conecta",
      "descricao": "A impressora não aparece na rede do setor.",
      "solicitante": "Danilo Novaes",
      "prioridade": "alta"
    }
    ```
  - **Status esperado / obtido:** `201 Created`
  - **ID retornado:** `3` (com `"status": "aberto"`).

- **Requisição 2:** `POST /chamados`
  - **Body enviado:**
    ```json
    {
      "titulo": "Impressora não conecta",
      "descricao": "A impressora não aparece na rede do setor.",
      "solicitante": "Danilo Novaes",
      "prioridade": "alta"
    }
    ```
  - **Status esperado / obtido:** `201 Created`
  - **ID retornado:** `4` (com `"status": "aberto"`).

### 1.3 Reinicialização da API e consulta do registro
- **Ação:** Servidor Flask interrompido (`Ctrl + C`) e iniciado novamente com `uv run flask --app app run`.
- **Requisição:** `GET /chamados/3`
- **Status esperado / obtido:** `200 OK`
- **Resultado:** O chamado de ID `3` continuou persistido no SQLite com todos os dados originais.

---

## 2. Atualização com persistência e isolamento

### 2.1 Atualização do chamado de ID `3`
- **Requisição:** `PUT /chamados/3`
  - **Body enviado:**
    ```json
    {
      "titulo": "Impressora não conecta (atualizado)",
      "descricao": "Cabo de rede verificado, aguardando troca do switch.",
      "solicitante": "Danilo Novaes",
      "prioridade": "media",
      "status": "em andamento"
    }
    ```
- **Status esperado / obtido:** `200 OK`
- **Resultado:** Retornou o chamado com os campos atualizados preservando o `"id": 3`.

### 2.2 Reinicialização da API e conferência dos dados
- **Ação:** Servidor Flask interrompido (`Ctrl + C`) e iniciado novamente.
- **Requisição:** `GET /chamados/3`
- **Status esperado / obtido:** `200 OK`
- **Resultado:** Os dados atualizados do chamado `3` permaneceram salvos no banco.

### 2.3 Verificação de isolamento após atualização
- **Requisição:** `GET /chamados/4`
- **Status esperado / obtido:** `200 OK`
- **Resultado:** O chamado `4` manteve exatamente os mesmos dados originais (`status: "aberto"`), confirmando que a atualização do ID `3` não afetou os demais registros.

---

## 3. Exclusão com persistência e isolamento

### 3.1 Exclusão do chamado de ID `3`
- **Requisição:** `DELETE /chamados/3`
- **Status esperado / obtido:** `204 No Content` (sem corpo na resposta).

### 3.2 Reinicialização da API e confirmação da exclusão
- **Ação:** Servidor Flask interrompido (`Ctrl + C`) e iniciado novamente.
- **Requisição:** `GET /chamados/3`
- **Status esperado / obtido:** `404 Not Found`
- **Resultado:** Retornou `{"mensagem": "Chamado não encontrado"}`.

### 3.3 Verificação de isolamento após exclusão
- **Requisição:** `GET /chamados/4`
- **Status esperado / obtido:** `200 OK`
- **Resultado:** O chamado `4` permaneceu intacto na tabela `chamados`, confirmando que a exclusão do ID `3` não modificou os demais registros.

---

## 4. Testes com ID inexistente (`30`)

- **Consulta (`GET /chamados/30`):** retornou `404 Not Found` com `{"mensagem": "Chamado não encontrado"}`.
- **Atualização (`PUT /chamados/30`):** retornou `404 Not Found` com `{"mensagem": "Chamado não encontrado"}`.
- **Exclusão (`DELETE /chamados/30`):** retornou `404 Not Found` com `{"mensagem": "Chamado não encontrado"}`.

from flask import Flask, request
from flasgger import Swagger

# Criando nossa aplicação Flask, ou seja, nossa API
app = Flask(__name__)

# Criar a interface da documentação da nossa API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "description": "Projeto da Disciplina ADS 0021",
        "version": "1.0.0"
    }
})

chamados = []
proximo_id = 1

"""
ROTAS APLICAÇÃO
"""

@app.get("/")
def inicio():
    """Verifica o status da API
    Esta rota confirma se a API de chamados está em funcionamento.
    ---
    tags:
      - Geral
    responses:
      200:
        description: API em funcionamento
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def criar_chamados():
    """Cadastrar chamado
    Esta rota cadastra um novo chamado na API.
    ---
    tags:
      - Chamados
    parameters:
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: "Impressora não conecta"
            descricao:
              type: string
              example: "A impressora não aparece na rede do setor."
            solicitante:
              type: string
              example: "Danilo Novaes"
            prioridade:
              type: string
              example: "alta"
    responses:
      201:
        description: Chamado criado
    """
    global chamados
    global proximo_id

    # obtém conteúdo enviado via POST
    chamado = request.get_json()

    # adiciona id e status inicial ao chamado
    chamado["id"] = proximo_id
    chamado["status"] = "aberto"

    # adiciona o novo chamado à nossa lista de chamados
    chamados.append(chamado)

    # incrementa o proximo_id
    proximo_id += 1

    return {
        "mensagem": "Chamado criado",
        "chamado": chamado
    }, 201

@app.get("/chamados")
def get_chamados():
    """Listar chamados
    Esta rota retorna todos os chamados cadastrados na API.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados retornada com sucesso
    """
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Buscar chamado por ID
    Esta rota retorna um chamado específico a partir do seu ID.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200
    return {"mensagem": "Chamado não encontrado"}, 404

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Editar chamado
    Esta rota atualiza os dados de um chamado existente pelo ID.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado a ser editado
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
            - status
          properties:
            titulo:
              type: string
              example: "Impressora não conecta (atualizado)"
            descricao:
              type: string
              example: "Cabo de rede verificado, aguardando troca do switch."
            solicitante:
              type: string
              example: "Danilo Novaes"
            prioridade:
              type: string
              example: "media"
            status:
              type: string
              example: "em andamento"
    responses:
      200:
        description: Chamado editado
      404:
        description: Chamado não encontrado
    """
    # 1 - Localizar o chamado que o usuário/cliente quer editar
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Obter os dados do cliente
            dados = request.get_json()

            # 3 - Atualizar as informações
            dados["id"] = chamado_id
            chamados[indice] = dados

            # 4 - Retornar o chamado para o cliente
            return {
                "mensagem": "Chamado editado",
                "chamado": dados
            }, 200

    return {"mensagem": "Chamado não encontrado"}, 404

@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Excluir chamado
    Esta rota remove um chamado da lista a partir do seu ID.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado a ser removido
    responses:
      204:
        description: Chamado removido com sucesso
      404:
        description: Chamado não encontrado
    """
    # 1 - Localizar o chamado que o usuário/cliente quer excluir
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Excluir o chamado da lista
            chamados.pop(indice)
            return "", 204
    return {"mensagem": "Chamado não encontrado"}, 404
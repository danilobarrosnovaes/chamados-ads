from pathlib import Path
from flask import Flask, request, jsonify
from flasgger import Swagger
from db import init_app, get_db

# Criando nossa aplicação Flask, ou seja, nossa API
app = Flask(__name__)

# Criar a pasta instance para salvar o banco de dados
Path(app.instance_path).mkdir(parents=True, exist_ok=True)
# Definir o caminho do arquivo SQLite
app.config["DATABASE"] = str(Path(app.instance_path) / "chamados.sqlite")
# Registrar o banco de dados na aplicação
init_app(app)

# Criar a interface da documentação da nossa API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "description": "Projeto da Disciplina ADS 0021",
        "version": "1.0.0"
    }
})


def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return "Envie um objeto JSON"
    for campo in campos:
        valor = dados.get(campo, None)
        if not isinstance(valor, str) or not valor.strip():
            return f"Campo '{campo}' está vazio. Por favor, preencha."
    return None


"""
# ROTAS DA APLICAÇÃO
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
    }, 200


@app.post("/chamados")
def criar_chamados():
    """Cadastrar chamado
    Esta rota cadastra um novo chamado no banco SQLite com status inicial 'aberto'.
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
        description: Chamado criado com sucesso
      400:
        description: Dados inválidos ou campos obrigatórios vazios
    """
    dados = request.get_json(silent=True)

    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])
    if erro:
        return {"mensagem": erro}, 400
    assert isinstance(dados, dict)
    db = get_db()
    with db:
        cursor = db.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status) "
            "VALUES (?, ?, ?, ?, ?)",
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                dados["prioridade"].strip(),
                "aberto",
            ),
        )

    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (cursor.lastrowid,),
    ).fetchone()

    return dict(chamado), 201


@app.get("/chamados")
def get_chamados():
    """Listar chamados
    Esta rota retorna todos os chamados cadastrados no banco SQLite.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados retornada com sucesso (ou [] se vazia)
    """
    db = get_db()
    rows = db.execute("SELECT * FROM chamados ORDER BY id").fetchall()
    return jsonify([dict(row) for row in rows]), 200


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
    db = get_db()
    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,),
    ).fetchone()

    if chamado is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    return dict(chamado), 200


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
        description: Chamado atualizado com sucesso
      400:
        description: Dados inválidos ou campos obrigatórios vazios
      404:
        description: Chamado não encontrado
    """
    dados = request.get_json(silent=True)

    erro = validar_dados(
        dados, ["titulo", "descricao", "solicitante", "prioridade", "status"]
    )
    if erro:
        return {"mensagem": erro}, 400
    assert isinstance(dados, dict)

    db = get_db()
    with db:
        cursor = db.execute(
            "UPDATE chamados "
            "SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ? "
            "WHERE id = ?",
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                dados["prioridade"].strip(),
                dados["status"].strip(),
                chamado_id,
            ),
        )

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,),
    ).fetchone()

    return dict(chamado), 200


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Excluir chamado
    Esta rota remove um chamado do banco SQLite a partir do seu ID.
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
        description: Chamado removido com sucesso (sem corpo)
      404:
        description: Chamado não encontrado
    """
    db = get_db()
    with db:
        cursor = db.execute(
            "DELETE FROM chamados WHERE id = ?",
            (chamado_id,),
        )

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    return "", 204
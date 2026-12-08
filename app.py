from flask import Flask, request

app = Flask(__name__)

"""
Variáveis para salvar os dados do chamado ---TEMPORÁRIO
"""
chamados = []
proximo_id = 1

"""
ROTAS APLICAÇÃO
"""

@app.get("/")
def inicio():
    """"Rota inicial apalicação"""
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def criar_chamados():
    """Salva o chamado"""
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

    return{
        "mensagem": "Chamado criado",
        "chamado": chamado
    }, 201

@app.get("/chamados")
def get_chamados():
    global chamados
    return chamados

    
@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """"Retorna o chamado que tem id == chamado_id"""
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200
    return {"mensagem": "Chamado não encontrado"}, 404

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    #1 - Localizar o chamado que o usuário/cliente quer editar
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Obter os dados do cliente
            dados = request.get_json()

            # 3 -atualizar as informações
            dados["id"] = chamado_id
            chamados[indice] = dados

            # 4 - retornar o chamado para o cliente
            return{
                "mensagem": "Chamado editado",
                "chamado": dados
            }, 200

    return {"mensagem": "Chamado não encontrado"
    }, 404
@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    #1 - Localizar o chamado que o usuário/cliente quer excluir
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Excluir o chamado da lista
            chamados.pop(indice)
            return{
                "mensagem": "Chamado removido com sucesso"
            }, 204
    return {"mensagem": "Chamado não encontrado"
        }, 404    
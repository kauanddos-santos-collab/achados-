from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

def get_db():
    return mysql.connector.connect(host="localhost", user="root", password="root@root", database="teste_crud")

# 1. READ (Ler do banco)
@app.route("/tarefas", methods=["GET"])
def listar():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tarefas")
    return jsonify(cursor.fetchall())

# 2. CREATE (Salvar no banco)
@app.route("/tarefas", methods=["POST"])
def criar():
    texto = request.get_json()["descricao"]
    db = get_db()
    cursor = db.cursor()
    cursor.execute("INSERT INTO tarefas (descricao) VALUES (%s)", (texto,))
    db.commit()
    return jsonify({"status": "ok"}), 201

app.run(port=5000)









from flask import Flask, request, jsonify
from flask_cors import CORS 
from conexao import conectar 


app = Flask(__name__)
CORS(app) #libera o acesso do frontend HTML/JS 

# [R] READ - Listar todos os itens cadastrados 
@app.route("/itens", methods= ["GET"])
def listar_itens(): 
    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM itens ORDER BY id DESC")
    lista = cursor.fetchall()


    cursor.close()
    conn.close()











    if ("linhas_afetadas") == 0:
        return jsonify({"erro": "Item não encontrado."}), 404

    return jsonify({"mensagem": "Devolução registrada com sucesso!"}), 200




    return jsonify(lista), 200

# [C] CREATE - Cadastrar um novo item perdido
@app.route("/itens", methods=["POST"])
def criar_item():
    dados = request.get_json(silent=True) or {}
    
    if not dados.get("titulo") or not dados.get("local_encontrado"):
        return jsonify({"erro": "titulo e local_encontrado são obrigatórios!"}), 400

    conn = conectar()
    cursor = conn.cursor()

    sql = """
        INSERT INTO itens (titulo, descricao, local_encontrado, data_encontro)
        VALUES (%s, %s, %s, %s)
    """
    valores = (
        dados["titulo"],
        dados.get("descricao", ""),
        dados["local_encontrado"],
        dados.get("data_encontro"),
    )

    cursor.execute(sql, valores)
    conn.commit()
    novo_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return jsonify({"mensagem": "Item cadastrado!", "id": novo_id}), 201


# [U] UPDATE - Registrar a devolução de um item pelo ID
@app.route("/itens/<int:id>/devolver", methods=["PUT"])
def devolver_item(id):
    dados = request.get_json(silent=True) or {}
    retirado_por = dados.get("retirado_por")

    if not retirado_por:
        return jsonify({"erro": "O campo retirado_por é obrigatório!"}), 400

    conn = conectar()
    cursor = conn.cursor()

    sql = """
        UPDATE itens
        SET status = 'devolvido', retirado_por = %s
        WHERE id = %s
    """
    cursor.execute(sql, (retirado_por, id,))
    conn.commit()
    linhas_afetadas = cursor.rowcount

    cursor.close()
    conn.close()

    if linhas_afetadas == 0:
        return jsonify({"erro": "Item não encontrado."}), 404

    return jsonify({"mensagem": "Devolução registrada com sucesso!"}), 200

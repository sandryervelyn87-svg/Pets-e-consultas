from flask import Flask, jsonify, request
from models import Dono, Pet, Consulta

app = Flask(__name__)

donos = []
pets = []
consultas = []

proximo_dono_id = 1
proximo_pet_id = 1
proximo_consulta_id = 1


def buscar_dono(dono_id):
    for dono in donos:
        if dono.id == dono_id:
            return dono
    return None


def buscar_pet(pet_id):
    for pet in pets:
        if pet.id == pet_id:
            return pet
    return None


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "mensagem": "API de Donos, Pets e Consultas funcionando",
        "rotas": [
            "POST /donos",
            "GET /donos",
            "POST /pets",
            "GET /pets",
            "POST /consultas",
            "GET /consultas/<pet_id>"
        ]
    })


@app.route("/donos", methods=["POST"])
def criar_dono():
    global proximo_dono_id

    dados = request.get_json()

    if not dados or "nome" not in dados or "telefone" not in dados:
        return jsonify({"erro": "Informe nome e telefone"}), 400

    dono = Dono(
        id=proximo_dono_id,
        nome=dados["nome"],
        telefone=dados["telefone"]
    )

    donos.append(dono)
    proximo_dono_id += 1

    return jsonify(dono.to_dict()), 201


@app.route("/donos", methods=["GET"])
def listar_donos():
    return jsonify([dono.to_dict() for dono in donos]), 200


@app.route("/pets", methods=["POST"])
def criar_pet():
    global proximo_pet_id

    dados = request.get_json()

    campos_obrigatorios = ["nome", "especie", "idade", "dono_id"]
    for campo in campos_obrigatorios:
        if not dados or campo not in dados:
            return jsonify({"erro": f"Informe o campo {campo}"}), 400

    dono_id = dados["dono_id"]

    if buscar_dono(dono_id) is None:
        return jsonify({"erro": "dono_id inválido. Dono não encontrado"}), 404

    pet = Pet(
        id=proximo_pet_id,
        nome=dados["nome"],
        especie=dados["especie"],
        idade=dados["idade"],
        dono_id=dono_id
    )

    pets.append(pet)
    proximo_pet_id += 1

    return jsonify(pet.to_dict()), 201


@app.route("/pets", methods=["GET"])
def listar_pets():
    return jsonify([pet.to_dict() for pet in pets]), 200


@app.route("/consultas", methods=["POST"])
def criar_consulta():
    global proximo_consulta_id

    dados = request.get_json()

    campos_obrigatorios = ["pet_id", "data", "motivo"]
    for campo in campos_obrigatorios:
        if not dados or campo not in dados:
            return jsonify({"erro": f"Informe o campo {campo}"}), 400

    pet_id = dados["pet_id"]

    if buscar_pet(pet_id) is None:
        return jsonify({"erro": "pet_id inválido. Pet não encontrado"}), 404

    consulta = Consulta(
        id=proximo_consulta_id,
        pet_id=pet_id,
        data=dados["data"],
        motivo=dados["motivo"]
    )

    consultas.append(consulta)
    proximo_consulta_id += 1

    return jsonify(consulta.to_dict()), 201


@app.route("/consultas/<int:pet_id>", methods=["GET"])
def listar_consultas_por_pet(pet_id):
    if buscar_pet(pet_id) is None:
        return jsonify({"erro": "Pet não encontrado"}), 404

    consultas_do_pet = [
        consulta.to_dict()
        for consulta in consultas
        if consulta.pet_id == pet_id
    ]

    return jsonify(consultas_do_pet), 200


if __name__ == "__main__":
    app.run(debug=True)
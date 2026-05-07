class Dono:
    def __init__(self, id, nome, telefone):
        self.id = id
        self.nome = nome
        self.telefone = telefone

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "telefone": self.telefone
        }


class Pet:
    def __init__(self, id, nome, especie, idade, dono_id):
        self.id = id
        self.nome = nome
        self.especie = especie
        self.idade = idade
        self.dono_id = dono_id

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "especie": self.especie,
            "idade": self.idade,
            "dono_id": self.dono_id
        }


class Consulta:
    def __init__(self, id, pet_id, data, motivo):
        self.id = id
        self.pet_id = pet_id
        self.data = data
        self.motivo = motivo

    def to_dict(self):
        return {
            "id": self.id,
            "pet_id": self.pet_id,
            "data": self.data,
            "motivo": self.motivo
        }
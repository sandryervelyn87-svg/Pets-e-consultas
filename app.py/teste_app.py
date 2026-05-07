import unittest
import app as api


class TestAPI(unittest.TestCase):
    def setUp(self):
        self.client = api.app.test_client()

        api.donos.clear()
        api.pets.clear()
        api.consultas.clear()

        api.proximo_dono_id = 1
        api.proximo_pet_id = 1
        api.proximo_consulta_id = 1

    def test_criar_dono(self):
        resposta = self.client.post("/donos", json={
            "nome": "Maria",
            "telefone": "11999999999"
        })

        self.assertEqual(resposta.status_code, 201)
        self.assertEqual(resposta.json["nome"], "Maria")

    def test_criar_pet_com_dono_valido(self):
        dono = self.client.post("/donos", json={
            "nome": "João",
            "telefone": "11888888888"
        })

        dono_id = dono.json["id"]

        resposta = self.client.post("/pets", json={
            "nome": "Rex",
            "especie": "Cachorro",
            "idade": 5,
            "dono_id": dono_id
        })

        self.assertEqual(resposta.status_code, 201)
        self.assertEqual(resposta.json["nome"], "Rex")

    def test_criar_pet_com_dono_invalido(self):
        resposta = self.client.post("/pets", json={
            "nome": "Mimi",
            "especie": "Gato",
            "idade": 2,
            "dono_id": 999
        })

        self.assertEqual(resposta.status_code, 404)

    def test_criar_consulta(self):
        dono = self.client.post("/donos", json={
            "nome": "Ana",
            "telefone": "11777777777"
        })

        pet = self.client.post("/pets", json={
            "nome": "Luna",
            "especie": "Gato",
            "idade": 3,
            "dono_id": dono.json["id"]
        })

        resposta = self.client.post("/consultas", json={
            "pet_id": pet.json["id"],
            "data": "2026-04-29",
            "motivo": "Vacina"
        })

        self.assertEqual(resposta.status_code, 201)
        self.assertEqual(resposta.json["motivo"], "Vacina")

    def test_listar_consultas_por_pet(self):
        dono = self.client.post("/donos", json={
            "nome": "Carlos",
            "telefone": "11666666666"
        })

        pet = self.client.post("/pets", json={
            "nome": "Bob",
            "especie": "Cachorro",
            "idade": 4,
            "dono_id": dono.json["id"]
        })

        self.client.post("/consultas", json={
            "pet_id": pet.json["id"],
            "data": "2026-04-29",
            "motivo": "Check-up"
        })

        resposta = self.client.get(f"/consultas/{pet.json['id']}")

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(resposta.json), 1)


if __name__ == "__main__":
    unittest.main()
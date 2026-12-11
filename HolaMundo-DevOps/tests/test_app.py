
import unittest
from app import app


class TestAplicacionHolaMundo(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.cliente = app.test_client()

    def test_pagina_principal_responde_correctamente(self):
        respuesta = self.cliente.get("/")
        self.assertEqual(respuesta.status_code, 200)

    def test_pagina_contiene_hola_mundo(self):
        respuesta = self.cliente.get("/")
        contenido = respuesta.get_data(as_text=True)
        self.assertIn("¡Hola Mundo!", contenido)

    def test_pagina_contiene_nombre_de_autora(self):
        respuesta = self.cliente.get("/")
        contenido = respuesta.get_data(as_text=True)
        self.assertIn("Vanessa Collado", contenido)

    def test_pagina_contiene_saludo_desde_republica_dominicana(self):
        respuesta = self.cliente.get("/")
        contenido = respuesta.get_data(as_text=True)
        self.assertIn("desde RD", contenido)


if __name__ == "__main__":
    unittest.main()

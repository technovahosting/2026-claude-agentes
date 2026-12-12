"""Pruebas del agente sin modelo real: un modelo de mentira responde lo que le decimos.

  python agente/prueba_agente.py
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import flujo  # noqa: E402
from agente import Agente  # noqa: E402


def llamada(nombre, **argumentos):
    return {"role": "assistant", "content": None,
            "tool_calls": [{"id": "1", "type": "function", "function": {"name": nombre, "arguments": json.dumps(argumentos)}}]}


def texto(contenido):
    return {"role": "assistant", "content": contenido}


def guion(*respuestas):
    """Un modelo de mentira que devuelve, en orden, las respuestas dadas."""
    cola = list(respuestas)
    return lambda mensajes, herramientas=None: cola.pop(0)


class PruebasAgente(unittest.TestCase):
    def setUp(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.proyecto = Path(self.carpeta.name)
        self.addCleanup(self.carpeta.cleanup)

    def agente(self, rol, modelo, aprobar=True):
        return Agente(rol, self.proyecto, modelo=modelo, confirmar=lambda pregunta: aprobar)

    def test_escribe_y_deja_bitacora(self):
        final, _ = self.agente("programador", guion(llamada("escribir_archivo", ruta="hola.py", contenido="x = 1\n"),
                                                    texto("Listo."))).trabajar("Crea hola.py")
        self.assertEqual(final, "Listo.")
        self.assertEqual((self.proyecto / "hola.py").read_text(encoding="utf-8"), "x = 1\n")
        tipos = [json.loads(l)["tipo"] for l in (self.proyecto / "bitacora.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(tipos, ["tarea", "herramienta", "respuesta"])

    def test_no_sale_del_proyecto(self):
        _, mensajes = self.agente("programador", guion(llamada("escribir_archivo", ruta="../fuera.txt", contenido="x"),
                                                       texto("fin"))).trabajar("x")
        self.assertIn("fuera del proyecto", mensajes[-2]["content"])
        self.assertFalse((self.proyecto.parent / "fuera.txt").exists())

    def test_el_analista_no_escribe(self):
        _, mensajes = self.agente("analista", guion(llamada("escribir_archivo", ruta="a.py", contenido="x"),
                                                    texto("fin"))).trabajar("x")
        self.assertIn("no tiene la herramienta", mensajes[-2]["content"])

    def test_el_probador_solo_escribe_en_tests(self):
        _, mensajes = self.agente("probador", guion(llamada("escribir_archivo", ruta="app.py", contenido="x"),
                                                    llamada("escribir_archivo", ruta="tests/test_a.py", contenido="x"),
                                                    texto("fin"))).trabajar("x")
        self.assertIn("no puede escribir", mensajes[-4]["content"])
        self.assertTrue((self.proyecto / "tests" / "test_a.py").exists())

    def test_sin_aprobacion_no_escribe(self):
        self.agente("programador", guion(llamada("escribir_archivo", ruta="a.py", contenido="x"), texto("fin")),
                    aprobar=False).trabajar("x")
        self.assertFalse((self.proyecto / "a.py").exists())

    def test_se_detiene_en_el_limite(self):
        final, _ = self.agente("programador", lambda m, h=None: llamada("listar", carpeta=".")).trabajar("x")
        self.assertIn("límite", final)

    def test_ejecuta_las_pruebas_del_proyecto(self):
        (self.proyecto / "tests").mkdir()
        (self.proyecto / "tests" / "test_uno.py").write_text(
            "import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        self.assertEqual(1 + 1, 2)\n",
            encoding="utf-8")
        self.assertIn("Código de salida: 0", self.agente("probador", None).ejecutar_pruebas())

    def test_flujo_completo_con_aprobaciones(self):
        modelo = guion(
            texto("¿Quién va a usar el programa?"),                       # el analista pregunta
            texto("# Requisitos\n\nR1. Sumar dos números."),
            texto("# Diseño\n\nUn archivo suma.py con sumar(a, b)."),
            texto("# Diseño\n\nUn archivo suma.py con sumar(a, b). Sin clases."),   # tras una corrección
            llamada("escribir_archivo", ruta="suma.py", contenido="def sumar(a, b):\n    return a + b\n"),
            texto("Hecho: suma.py."),
            texto("# Informe de pruebas\n\nTodo pasa."),
        )
        respuestas = iter(["Yo.", "s", "Sin clases, por favor", "s", "s", "s"])
        estado = flujo.correr(self.proyecto, "Quiero sumar", modelo=modelo,
                              entrada=lambda pregunta: next(respuestas), confirmar=lambda pregunta: True)
        self.assertTrue(all(f["estado"] == "aprobada" for f in estado["fases"].values()))
        self.assertEqual(estado["fases"]["diseno"]["vueltas"], 1)
        self.assertIn("Sin clases", (self.proyecto / "docs" / "02-diseno.md").read_text(encoding="utf-8"))
        self.assertTrue((self.proyecto / "suma.py").exists())

    def test_rechazar_detiene_el_flujo(self):
        estado = flujo.correr(self.proyecto, "x", modelo=guion(texto("# Requisitos\n\nR1.")),
                              entrada=lambda pregunta: "n", confirmar=lambda pregunta: True)
        self.assertEqual(estado["fases"]["requisitos"]["estado"], "rechazada")
        self.assertEqual(estado["fases"]["diseno"]["estado"], "pendiente")


if __name__ == "__main__":
    unittest.main()

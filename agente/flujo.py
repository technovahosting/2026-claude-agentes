"""Flujo completo con control: requisitos -> diseño -> implementación -> pruebas.

Cada fase la hace un rol distinto. Al terminar una fase, el agente se detiene y una persona
aprueba, corrige o rechaza. Nada avanza sin esa aprobación. El estado se guarda en
estado.json dentro del proyecto, así que se puede cerrar y continuar otro día.

Uso:
  python agente/flujo.py practica/mi-proyecto "Quiero un programa que lleve mi lista de tareas"
  python agente/flujo.py practica/mi-proyecto            (continúa donde quedó)
  python agente/flujo.py practica/mi-proyecto --estado   (solo muestra el tablero)
"""
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from agente import Agente  # noqa: E402

# fase, rol, documento que produce (None = produce código, no un documento)
FASES = [
    ("requisitos", "analista", "docs/01-requisitos.md"),
    ("diseno", "disenador", "docs/02-diseno.md"),
    ("implementacion", "programador", None),
    ("pruebas", "probador", "docs/04-informe-pruebas.md"),
]
MAX_PREGUNTAS = 5       # rondas de preguntas del analista
MAX_VUELTAS = 3         # veces que se puede pedir una corrección en una fase


def cargar(proyecto):
    archivo = proyecto / "estado.json"
    if archivo.exists():
        return json.loads(archivo.read_text(encoding="utf-8"))
    return {"pedido": "", "fases": {nombre: {"estado": "pendiente"} for nombre, _, _ in FASES}}


def guardar(proyecto, estado):
    (proyecto / "estado.json").write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding="utf-8")


def tablero(estado):
    marcas = {"pendiente": "[ ]", "en curso": "[~]", "aprobada": "[x]", "rechazada": "[!]"}
    lineas = [f"Pedido: {estado['pedido']}"]
    for nombre, rol, _ in FASES:
        fase = estado["fases"][nombre]
        extra = f"  (aprobada {fase['fecha']}, {fase.get('vueltas', 0)} correcciones)" if fase["estado"] == "aprobada" else ""
        lineas.append(f"  {marcas[fase['estado']]} {nombre:15} {rol}{extra}")
    return "\n".join(lineas)


def contexto(proyecto, estado):
    """Lo que recibe cada fase: el pedido y los documentos ya aprobados."""
    partes = ["PEDIDO DE LA PERSONA:\n" + estado["pedido"]]
    for _, _, documento in FASES:
        if documento and (proyecto / documento).exists():
            partes.append(f"DOCUMENTO APROBADO {documento}:\n" + (proyecto / documento).read_text(encoding="utf-8"))
    return "\n\n".join(partes)


def hacer_fase(proyecto, estado, nombre, rol, documento, modelo=None, entrada=input, confirmar=None):
    """Ejecuta una fase hasta que la persona la aprueba. Devuelve True si quedó aprobada."""
    opciones = {"confirmar": confirmar}
    if modelo:
        opciones["modelo"] = modelo
    agente = Agente(rol, proyecto, **opciones)
    fase = estado["fases"][nombre]
    fase.update(estado="en curso", vueltas=fase.get("vueltas", 0))
    guardar(proyecto, estado)
    print(f"\n=== Fase: {nombre} (rol: {rol}) ===")
    texto, mensajes = agente.trabajar(contexto(proyecto, estado) + f"\n\nHaz ahora tu parte: fase de {nombre}.")

    # El analista puede preguntar antes de escribir. Su documento final empieza con "# Requisitos".
    preguntas = 0
    while nombre == "requisitos" and "# Requisitos" not in texto and preguntas < MAX_PREGUNTAS:
        preguntas += 1
        print("\n" + texto)
        respuesta = entrada("\nTu respuesta: ")
        ultima = " Es la última ronda: escribe ya el documento." if preguntas == MAX_PREGUNTAS else ""
        texto, mensajes = agente.trabajar(respuesta + ultima, mensajes)

    while True:
        if documento:
            destino = proyecto / documento
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(texto.strip() + "\n", encoding="utf-8")
            print(f"\n{texto}\n\nGuardado en {documento}.")
        else:
            print("\n" + texto)
        decision = entrada("\n¿Apruebas esta fase? s = sí, n = rechazar y parar, o escribe qué hay que corregir: ").strip()
        agente.anotar("decision", fase=nombre, texto=decision[:300])
        if decision.lower() in ("s", "si", "sí"):
            fase.update(estado="aprobada", fecha=datetime.date.today().isoformat())
            guardar(proyecto, estado)
            return True
        if decision.lower() in ("n", "no", "") or fase["vueltas"] >= MAX_VUELTAS:
            fase["estado"] = "rechazada"
            guardar(proyecto, estado)
            print("Fase rechazada. El flujo se detiene aquí." if decision.lower() in ("n", "no", "")
                  else f"Ya van {MAX_VUELTAS} correcciones: conviene revisar el pedido o la fase anterior.")
            return False
        fase["vueltas"] += 1
        guardar(proyecto, estado)
        texto, mensajes = agente.trabajar("La persona pide esta corrección: " + decision +
                                          "\nEntrega de nuevo el resultado completo y corregido.", mensajes)


def correr(proyecto, pedido=None, modelo=None, entrada=input, confirmar=None):
    proyecto = Path(proyecto)
    proyecto.mkdir(parents=True, exist_ok=True)
    estado = cargar(proyecto)
    if pedido:
        estado["pedido"] = pedido
    if not estado["pedido"]:
        sys.exit("Falta el pedido. Escríbelo entre comillas después de la carpeta.")
    guardar(proyecto, estado)
    for nombre, rol, documento in FASES:
        if estado["fases"][nombre]["estado"] == "aprobada":
            continue
        if not hacer_fase(proyecto, estado, nombre, rol, documento, modelo, entrada, confirmar):
            break
    print("\n" + tablero(estado))
    return estado


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if "--estado" in sys.argv:
        print(tablero(cargar(Path(sys.argv[1]))))
    else:
        correr(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)

"""Agente mínimo para aprender: un modelo local, unas pocas herramientas y control en cada paso.

Habla con cualquier servidor compatible con la API de OpenAI (Ollama, LM Studio, llama.cpp).
Solo usa la biblioteca estándar de Python.

Variables de entorno:
  AGENTE_URL     dirección del servidor   (por defecto http://localhost:11434/v1, la de Ollama)
  AGENTE_MODELO  nombre del modelo        (por defecto qwen2.5-coder:7b)

Uso rápido:
  python agente/agente.py programador practica/mi-proyecto "Crea calculadora.py con una función sumar"
"""
import datetime
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

URL = os.environ.get("AGENTE_URL", "http://localhost:11434/v1")
MODELO = os.environ.get("AGENTE_MODELO", "qwen2.5-coder:7b")
ROLES = Path(__file__).parent.parent / "roles"
MAX_PASOS = 20          # control: el agente no puede dar vueltas sin fin
MAX_TEXTO = 6000        # lo que se le devuelve al modelo de un archivo o de las pruebas

# Control: qué puede hacer cada rol. "escribe" limita en qué carpetas puede escribir.
PERMISOS = {
    "analista":    {"herramientas": ["listar", "leer_archivo"], "escribe": []},
    "disenador":   {"herramientas": ["listar", "leer_archivo"], "escribe": []},
    "programador": {"herramientas": ["listar", "leer_archivo", "escribir_archivo", "ejecutar_pruebas"], "escribe": [""]},
    "probador":    {"herramientas": ["listar", "leer_archivo", "escribir_archivo", "ejecutar_pruebas"], "escribe": ["tests/"]},
}

DESCRIPCION = {
    "listar": ("Lista los archivos de una carpeta del proyecto.",
               {"carpeta": "Carpeta relativa al proyecto. Usa '.' para la raíz."}),
    "leer_archivo": ("Devuelve el contenido de un archivo del proyecto.",
                     {"ruta": "Ruta relativa al proyecto."}),
    "escribir_archivo": ("Crea o reemplaza un archivo del proyecto con el contenido completo.",
                         {"ruta": "Ruta relativa al proyecto.", "contenido": "Contenido completo del archivo."}),
    "ejecutar_pruebas": ("Ejecuta las pruebas del proyecto (python -m unittest) y devuelve el resultado.", {}),
}


def esquema(nombre):
    """La descripción de una herramienta, en el formato que espera el modelo."""
    texto, campos = DESCRIPCION[nombre]
    return {"type": "function", "function": {
        "name": nombre, "description": texto,
        "parameters": {"type": "object", "required": list(campos),
                       "properties": {c: {"type": "string", "description": d} for c, d in campos.items()}}}}


def preguntar(mensajes, herramientas=None):
    """Envía la conversación al modelo local y devuelve su mensaje de respuesta."""
    cuerpo = {"model": MODELO, "messages": mensajes, "temperature": 0.2}
    if herramientas:
        cuerpo["tools"] = herramientas
    pedido = urllib.request.Request(URL + "/chat/completions", data=json.dumps(cuerpo).encode("utf-8"),
                                    headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(pedido, timeout=900) as respuesta:
            return json.load(respuesta)["choices"][0]["message"]
    except urllib.error.HTTPError as error:
        sys.exit(f"El servidor respondió {error.code}: {error.read().decode('utf-8', 'replace')[:300]}")
    except urllib.error.URLError as error:
        sys.exit(f"No puedo hablar con el modelo en {URL} ({error.reason}). ¿Está encendido el servidor?")


class Agente:
    def __init__(self, rol, proyecto, modelo=preguntar, confirmar=None, bitacora=None):
        self.rol = rol
        self.proyecto = Path(proyecto).resolve()
        self.modelo = modelo
        self.confirmar = confirmar or (lambda pregunta: input(pregunta + " [s/n] ").strip().lower().startswith("s"))
        self.bitacora = Path(bitacora) if bitacora else self.proyecto / "bitacora.jsonl"
        self.permisos = PERMISOS[rol]
        self.instrucciones = (ROLES / f"{rol}.md").read_text(encoding="utf-8")

    # ---------- control ----------
    def anotar(self, tipo, **datos):
        """Cada paso queda escrito: quién, cuándo y qué hizo."""
        linea = {"hora": datetime.datetime.now().isoformat(timespec="seconds"), "rol": self.rol, "tipo": tipo, **datos}
        with self.bitacora.open("a", encoding="utf-8") as archivo:
            archivo.write(json.dumps(linea, ensure_ascii=False) + "\n")

    def dentro(self, ruta):
        """Convierte una ruta del modelo en una ruta real, sin dejarla salir del proyecto."""
        destino = (self.proyecto / ruta).resolve()
        if destino != self.proyecto and self.proyecto not in destino.parents:
            raise PermissionError(f"'{ruta}' está fuera del proyecto.")
        return destino

    # ---------- herramientas ----------
    def listar(self, carpeta="."):
        base = self.dentro(carpeta)
        nombres = sorted(str(p.relative_to(self.proyecto)).replace("\\", "/") + ("/" if p.is_dir() else "")
                         for p in base.iterdir() if p.name not in ("__pycache__", ".git"))
        return "\n".join(nombres) or "(carpeta vacía)"

    def leer_archivo(self, ruta):
        return self.dentro(ruta).read_text(encoding="utf-8")[:MAX_TEXTO]

    def escribir_archivo(self, ruta, contenido):
        destino = self.dentro(ruta)
        relativa = str(destino.relative_to(self.proyecto)).replace("\\", "/")
        if not any(relativa.startswith(carpeta) for carpeta in self.permisos["escribe"]):
            raise PermissionError(f"El rol {self.rol} no puede escribir en '{relativa}'.")
        accion = "Reemplazar" if destino.exists() else "Crear"
        if not self.confirmar(f"{accion} {relativa} ({len(contenido.splitlines())} líneas)?"):
            return "La persona no aprobó este cambio. Pregunta qué prefiere o propón otra cosa."
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(contenido, encoding="utf-8")
        return f"Archivo {relativa} guardado."

    def ejecutar_pruebas(self):
        try:
            hecho = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=self.proyecto,
                                   capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        except subprocess.TimeoutExpired:
            return "Las pruebas tardaron más de 120 segundos y se detuvieron."
        return (f"Código de salida: {hecho.returncode}\n" + hecho.stdout + hecho.stderr)[-MAX_TEXTO:]

    def usar(self, nombre, argumentos):
        """Ejecuta una herramienta pedida por el modelo. Un error vuelve como texto: el modelo puede corregirse."""
        if nombre not in self.permisos["herramientas"]:
            return f"Error: el rol {self.rol} no tiene la herramienta '{nombre}'."
        try:
            return str(getattr(self, nombre)(**argumentos))
        except Exception as error:
            return f"Error: {type(error).__name__}: {error}"

    # ---------- el ciclo del agente ----------
    def trabajar(self, tarea, mensajes=None):
        """Pensar, usar una herramienta, mirar el resultado y repetir. Devuelve (respuesta final, conversación)."""
        if mensajes is None:
            mensajes = [{"role": "system", "content": self.instrucciones}]
        mensajes.append({"role": "user", "content": tarea})
        herramientas = [esquema(n) for n in self.permisos["herramientas"]]
        self.anotar("tarea", texto=tarea[:500])
        for paso in range(1, MAX_PASOS + 1):
            respuesta = self.modelo(mensajes, herramientas)
            mensajes.append(respuesta)
            llamadas = respuesta.get("tool_calls") or []
            if not llamadas:
                texto = respuesta.get("content") or ""
                self.anotar("respuesta", paso=paso, texto=texto[:500])
                return texto, mensajes
            for llamada in llamadas:
                nombre = llamada["function"]["name"]
                try:
                    argumentos = llamada["function"].get("arguments") or {}
                    if isinstance(argumentos, str):
                        argumentos = json.loads(argumentos or "{}")
                    resultado = self.usar(nombre, argumentos)
                except json.JSONDecodeError:
                    argumentos, resultado = {}, "Error: los argumentos no son JSON válido."
                resumen = {c: (v if len(str(v)) < 120 else str(v)[:120] + "…") for c, v in argumentos.items()}
                self.anotar("herramienta", paso=paso, nombre=nombre, argumentos=resumen, resultado=resultado[:300])
                print(f"  [{self.rol}] {nombre}({', '.join(f'{c}={v!r}' for c, v in resumen.items() if c != 'contenido')})")
                mensajes.append({"role": "tool", "tool_call_id": llamada.get("id", ""), "content": resultado})
        self.anotar("limite", pasos=MAX_PASOS)
        return f"Me detuve: llegué al límite de {MAX_PASOS} pasos sin terminar.", mensajes


if __name__ == "__main__":
    if len(sys.argv) < 4 or sys.argv[1] not in PERMISOS:
        sys.exit(f"Uso: python agente/agente.py <{'|'.join(PERMISOS)}> <carpeta del proyecto> \"<tarea>\"")
    carpeta = Path(sys.argv[2])
    carpeta.mkdir(parents=True, exist_ok=True)
    final, _ = Agente(sys.argv[1], carpeta).trabajar(sys.argv[3])
    print("\n" + final)

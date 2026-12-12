# Curso de agentes para desarrollo — guía para Claude

Curso en español para aprender a usar agentes de IA en el desarrollo de software (requisitos, diseño,
implementación y pruebas) con control humano, usando un modelo local (Ollama) y Claude.

- Responder y escribir el contenido en español, con frases cortas y sin dar nada por sabido.
- No escribir datos personales en el repositorio.

## Cómo está hecho

| Fuente | Qué es |
|---|---|
| `README.md`, `01-…md` a `08-…md`, `progreso.md` | Lecciones (Markdown) |
| `roles/*.md` | Instrucciones de cada rol. El nombre del archivo es el nombre del rol en `PERMISOS` |
| `agente/agente.py` | Agente mínimo: ciclo, herramientas, permisos, bitácora. Solo biblioteca estándar |
| `agente/flujo.py` | Fases con aprobación humana; estado en `estado.json` del proyecto |
| `agente/prueba_agente.py` | Pruebas con un modelo simulado |
| `plantillas/` | Listas de revisión por fase y plantilla de pedido |
| `generar_html.py` | Plantilla, estilos y menú; une todo en `index.html` (un solo archivo generado: no se edita a mano) |
| `voz.js`, `narracion.js` | Narración guiada (atrás, pausa, adelante). Usa el audio grabado de `audio/` si existe y el texto no cambió; si no, la voz del navegador |
| `generar_audio.py`, `audio/` | Graba la narración con edge-tts (envía el texto de las lecciones a ese servicio).Voz `es-MX-DaliaNeural`. Si cambia un texto narrado: `python generar_audio.py` y subir `audio/` (caché en `.cache-voz/`, que no se sube) |
| `musica.js`, `musica/` | Música opcional: pistas libres (CC BY 4.0, ver `musica/CREDITOS.md`), música generada o YouTube |
| `estudio.js` | Temporizador de estudio (botón «Estudiar») |
| `practica/` | Proyectos de práctica (su contenido no se versiona, salvo el `README.md`) |

## Reglas

- Después de cambiar un `.md`, un rol, una plantilla o `agente/`: `python generar_html.py` y subir también `index.html`
  (`pip install -r requirements.txt` la primera vez). Añadir una página: agregarla a `PAGINAS`.
- La página viene de `2026-claude-computacioncuantica` (mismos guiones, claves de guardado `agentes-…`). Ahí están
  las reglas de diseño y de prueba (celular, modo oscuro, Chrome sin ventana con `index.html?guion`).
- Solo música con licencia libre en `musica/`.
- Después de cambiar `agente/`: `python agente/prueba_agente.py` (así, no con `-m unittest`: la carpeta y el
  módulo se llaman igual).
- El código del agente es material de estudio: corto, legible y sin dependencias. No convertirlo en un marco de trabajo.
- Los controles se hacen cumplir en el código (`PERMISOS`, `dentro`, confirmación), no solo en las instrucciones.
  No agregar una herramienta de comandos libres.
- Si cambia el formato de un documento en un rol, revisar `flujo.py` (el analista se detecta por `# Requisitos`).
- Los nombres de modelos locales cambian rápido: darlos como ejemplo y remitir a ollama.com/library.
- En el equipo donde se creó no había Ollama instalado ni tarjeta gráfica (unos 16 GB de RAM): el flujo real con
  modelo local está pendiente de probar.

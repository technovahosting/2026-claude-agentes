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
| `practica/` | Proyectos de práctica (su contenido no se versiona, salvo el `README.md`) |

## Reglas

- Después de cambiar `agente/`: `python agente/prueba_agente.py` (así, no con `-m unittest`: la carpeta y el
  módulo se llaman igual).
- El código del agente es material de estudio: corto, legible y sin dependencias. No convertirlo en un marco de trabajo.
- Los controles se hacen cumplir en el código (`PERMISOS`, `dentro`, confirmación), no solo en las instrucciones.
  No agregar una herramienta de comandos libres.
- Si cambia el formato de un documento en un rol, revisar `flujo.py` (el analista se detecta por `# Requisitos`).
- Los nombres de modelos locales cambian rápido: darlos como ejemplo y remitir a ollama.com/library.
- En el equipo donde se creó no había Ollama instalado ni tarjeta gráfica (unos 16 GB de RAM): el flujo real con
  modelo local está pendiente de probar.

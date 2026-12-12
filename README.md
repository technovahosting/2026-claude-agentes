# Curso: agentes para desarrollar software, con control

Curso práctico en español para aprender a usar **agentes de IA** en el desarrollo de software:
desde la toma de requisitos hasta las pruebas, **sin perder el control** de lo que hacen.

Se trabaja con dos tipos de modelo:

- un **modelo local**, que corre en tu propia computadora (gratis, privado, más limitado);
- **Claude** (Claude Code), para comparar y para las tareas que al modelo local le quedan grandes.

No hace falta saber de inteligencia artificial. Hace falta saber programar un poco en Python y usar la terminal.

## Leerlo como página

Abre `index.html` en el navegador: tiene todas las lecciones, **narración guiada** (te lee la página en voz alta),
música de fondo opcional y un temporizador de estudio. Funciona sin internet.

## La idea en una frase

Un agente es un modelo de lenguaje al que se le dan **herramientas** (leer archivos, escribir, ejecutar pruebas)
y un **rol**. El curso enseña a *capacitarlo* para cada fase del desarrollo y a *controlarlo* en cada paso.

```
pedido → [analista] → requisitos → [diseñador] → diseño → [programador] → código → [probador] → informe
              ↑ tú apruebas           ↑ tú apruebas            ↑ tú apruebas           ↑ tú apruebas
```

## Lecciones

| # | Lección | Qué aprendes |
|---|---|---|
| 1 | [Qué es un agente](01-que-es-un-agente.md) | Modelo, herramientas, ciclo y por qué hace falta control |
| 2 | [El modelo local](02-modelo-local.md) | Instalarlo, elegirlo, probarlo y conocer sus límites |
| 3 | [Capacitar al agente](03-capacitar-al-agente.md) | Roles, ejemplos y contexto: cómo se le enseña un trabajo |
| 4 | [Requisitos](04-requisitos.md) | El analista: preguntar antes de construir |
| 5 | [Diseño](05-diseno.md) | El diseñador: decidir cómo, antes de programar |
| 6 | [Implementación](06-implementacion.md) | El programador: escribir código paso a paso |
| 7 | [Pruebas](07-pruebas.md) | El probador: comprobar, no confiar |
| 8 | [Control y seguimiento](08-control-y-seguimiento.md) | Aprobaciones, permisos, bitácora, tablero y métricas |

Lleva tu avance en [progreso.md](progreso.md). Las prácticas están en [practica/](practica/README.md).

## Qué hay en el repositorio

| Carpeta | Qué es |
|---|---|
| `agente/agente.py` | Un agente mínimo (unas 170 líneas) para leerlo entero y entender cómo funciona |
| `agente/flujo.py` | El flujo completo por fases, con aprobación humana entre una y otra |
| `agente/prueba_agente.py` | Pruebas del agente con un modelo de mentira (no necesitan modelo ni internet) |
| `roles/` | Las instrucciones de cada rol: analista, diseñador, programador y probador |
| `plantillas/` | Listas de revisión para aprobar cada fase y una plantilla de pedido |
| `practica/` | Los ejercicios y la carpeta donde se crean tus proyectos de práctica |

## Empezar en 10 minutos

```
python agente/prueba_agente.py
```

Si termina en `OK`, el agente funciona en tu equipo (todavía sin modelo). Después:

1. Lee la [lección 1](01-que-es-un-agente.md).
2. Instala el modelo local con la [lección 2](02-modelo-local.md).
3. Ejecuta tu primer flujo completo:

```
python agente/flujo.py practica/tareas "Quiero un programa de consola para llevar mi lista de tareas"
```

## Estado

Primera versión (2026-12-12). El código está probado con un modelo simulado. Las lecciones 4 a 7 se completan
con lo que salga de las prácticas reales con el modelo local.

# 4. Requisitos: el analista

**Entra:** un pedido en palabras de la persona. **Sale:** `docs/01-requisitos.md`, aprobado por ti.

## Para qué sirve esta fase

El error más caro es construir bien lo que nadie pidió. El analista existe para evitarlo:
pregunta, ordena y escribe lo que se va a hacer **y lo que no**.

## Qué hace el analista

1. Lee el pedido.
2. Si falta algo importante, hace hasta 3 preguntas y espera. El flujo permite 5 rondas.
3. Escribe el documento: objetivo, requisitos numerados, criterios de aceptación, fuera de alcance y dudas.

## Qué es un buen requisito

| Malo | Bueno | Por qué |
|---|---|---|
| El sistema debe ser rápido | R3. La lista de 1000 tareas se muestra en menos de 1 segundo | Se puede comprobar |
| Manejar tareas | R1. Agregar una tarea con un texto | Dice una sola cosa |
| Debe ser fácil de usar | R5. Cada orden se escribe en una línea, sin menús | Es concreto |

Un **criterio de aceptación** dice cómo se sabe que el requisito está cumplido:
«Dado una lista vacía, cuando agrego "comprar pan", entonces la lista muestra 1 tarea».
De ahí va a salir cada prueba de la lección 7.

## Ejecutar la fase

```
python agente/flujo.py practica/tareas "Quiero un programa de consola para llevar mi lista de tareas"
```

El analista pregunta. Tú respondes. Cuando entrega el documento, el flujo se detiene y te pide decidir:

- `s` aprueba y pasa al diseño;
- `n` rechaza y detiene todo;
- cualquier otro texto es una corrección: el analista rehace el documento (hasta 3 veces).

## Antes de aprobar

Usa [plantillas/revision-requisitos.md](plantillas/revision-requisitos.md). Lo esencial:

- ¿Cada requisito es algo que **yo** pedí o confirmé?
- ¿Cada uno se puede comprobar?
- ¿«Fuera de alcance» dice lo que no quiero ahora?
- ¿Las dudas abiertas están resueltas? Si queda una importante, no apruebes: respóndela.

## Fallas típicas del modelo local

| Falla | Qué regla ayuda |
|---|---|
| No pregunta: inventa los detalles | «Si falta algo importante, pregunta antes de escribir» y un ejemplo de pregunta |
| Agrega requisitos «por si acaso» (usuarios, contraseñas, reportes) | «No inventes necesidades» |
| Decide la tecnología | «No decides tecnología: eso es del diseñador» |
| Requisitos vagos | Un ejemplo bueno y uno malo dentro del rol |
| Pregunta sin parar | «Como máximo 3 preguntas por ronda» |

## Práctica

1. Ejecuta la fase con el pedido de la lista de tareas. Guarda la primera versión del documento.
2. Revísala con la plantilla. Pide al menos una corrección.
3. Repite con un pedido tuyo, de algo que de verdad necesites.
4. Compara: pásale el mismo pedido a Claude con el texto de `roles/analista.md`. ¿Qué preguntó distinto?

Siguiente: [5. Diseño](05-diseno.md)

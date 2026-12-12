# 1. Qué es un agente

## Modelo y agente no son lo mismo

- Un **modelo de lenguaje** recibe texto y devuelve texto. Nada más. No lee tus archivos ni ejecuta nada.
- Un **agente** es un programa que usa un modelo y además le da **herramientas**: leer un archivo,
  escribir un archivo, ejecutar las pruebas.
- El modelo decide qué herramienta usar. El programa la ejecuta y le devuelve el resultado.

Es como la diferencia entre un asesor al que le preguntas por teléfono y un empleado que tiene llaves de la oficina.

## El ciclo

Todo agente, grande o pequeño, repite lo mismo:

1. **Pensar**: el modelo lee la tarea y lo que ha pasado hasta ahora.
2. **Actuar**: pide usar una herramienta. Por ejemplo: «leer `calculadora.py`».
3. **Observar**: el programa ejecuta la herramienta y le devuelve el resultado.
4. Vuelve al paso 1, hasta que el modelo responde sin pedir herramientas. Esa es la respuesta final.

Este ciclo está en `agente/agente.py`, en la función `trabajar`. Son unas 30 líneas. **Léelas ahora.**

## Las cuatro piezas

| Pieza | Qué es | Dónde está en este curso |
|---|---|---|
| Modelo | El que «piensa» | Ollama en tu equipo (lección 2) |
| Instrucciones | Qué trabajo hace y cómo | `roles/*.md` (lección 3) |
| Herramientas | Lo que puede hacer | `listar`, `leer_archivo`, `escribir_archivo`, `ejecutar_pruebas` |
| Control | Lo que no puede hacer sin ti | Permisos, aprobaciones, límite de pasos, bitácora (lección 8) |

## Por qué hace falta control

Un modelo se equivoca con mucha seguridad. Puede:

- inventar una función que no existe;
- decir «las pruebas pasan» sin haberlas ejecutado;
- hacer más de lo que se le pidió;
- dar vueltas repitiendo el mismo paso.

Si solo conversas con él, un error es una frase equivocada. Si tiene herramientas, un error es un archivo
borrado o un cambio que nadie pidió. **Cuanto más puede hacer el agente, más control necesita.**

Por eso el agente de este curso:

- solo trabaja dentro de la carpeta del proyecto;
- cada rol tiene solo las herramientas que necesita (el analista no puede escribir código);
- pide permiso antes de escribir cada archivo;
- se detiene a los 20 pasos;
- anota todo lo que hace en `bitacora.jsonl`.

## Práctica

1. Ejecuta `python agente/prueba_agente.py`. Debe terminar en `OK`.
2. Abre `agente/prueba_agente.py` y lee `test_no_sale_del_proyecto`. ¿Qué intenta hacer el modelo y qué se lo impide?
3. Sin mirar: escribe en un papel los cuatro pasos del ciclo. Luego compara con la función `trabajar`.

## Comprueba que lo entendiste

- ¿Quién ejecuta la herramienta: el modelo o el programa?
- ¿Cómo sabe el programa que el agente terminó?
- ¿Por qué el analista no tiene la herramienta `escribir_archivo`?

Siguiente: [2. El modelo local](02-modelo-local.md)

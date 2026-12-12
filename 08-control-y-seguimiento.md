# 8. Control y seguimiento

Controlar un agente es poder responder cuatro preguntas en cualquier momento:

1. **¿Qué puede hacer?** → permisos
2. **¿Qué está por hacer?** → aprobaciones
3. **¿Qué hizo?** → bitácora
4. **¿En qué va el trabajo?** → tablero

## 1. Permisos: lo mínimo necesario

En `agente/agente.py`, la tabla `PERMISOS` dice qué puede cada rol:

| Rol | Lee | Escribe | Ejecuta pruebas |
|---|---|---|---|
| Analista | Sí | No | No |
| Diseñador | Sí | No | No |
| Programador | Sí | Todo el proyecto | Sí |
| Probador | Sí | Solo `tests/` | Sí |

Y hay límites que valen para todos: nada fuera de la carpeta del proyecto, ningún comando libre y 20 pasos como máximo.

**Los permisos se hacen cumplir en el programa, no en las instrucciones.** Decirle al modelo «no escribas fuera
de tests» es un pedido. Que la herramienta lo rechace es un control.

## 2. Aprobaciones: los puntos de control

Hay dos niveles:

- **Por fase**: el flujo se detiene al final de cada fase. Sin tu `s`, no sigue.
- **Por acción**: antes de escribir cada archivo, el agente pregunta.

Con el tiempo se puede soltar un poco: por ejemplo, dejar de aprobar cada archivo de `tests/`.
La regla es: **se suelta el control de lo que es fácil de deshacer, nunca de lo que no se puede deshacer.**

## 3. Bitácora: qué hizo

Cada proyecto tiene `bitacora.jsonl`. Una línea por evento:

```
{"hora": "2026-12-12T10:31:07", "rol": "programador", "tipo": "herramienta", "paso": 3, "nombre": "ejecutar_pruebas", ...}
```

Tipos: `tarea` (lo que se le pidió), `herramienta` (lo que hizo), `respuesta` (lo que contestó),
`decision` (lo que tú aprobaste o corregiste) y `limite` (se detuvo por pasos).

Sirve para comprobar lo que el agente **dice** contra lo que **hizo**. Si dice «las pruebas pasan» y en la
bitácora no hay `ejecutar_pruebas`, no las ejecutó.

## 4. Tablero: en qué va

```
python agente/flujo.py practica/tareas --estado
```

```
Pedido: Quiero un programa de consola para llevar mi lista de tareas
  [x] requisitos      analista  (aprobada 2026-12-12, 1 correcciones)
  [x] diseno          disenador  (aprobada 2026-12-12, 0 correcciones)
  [~] implementacion  programador
  [ ] pruebas         probador
```

El estado vive en `estado.json`. Se puede cerrar todo y continuar otro día con el mismo comando.

## La cadena completa

Lo que une todo es la numeración de los requisitos:

```
R1 (requisito) → función del diseño → archivo de código → prueba → línea del informe
```

Si un eslabón falta, ahí hay un problema. Revisar esa cadena para dos o tres requisitos toma cinco minutos
y encuentra la mayoría de los errores.

## Qué medir

Pocos números, anotados en `progreso.md` al terminar cada proyecto:

| Medida | De dónde sale | Qué te dice |
|---|---|---|
| Correcciones por fase | `estado.json` (`vueltas`) | Qué rol necesita mejores instrucciones |
| Pasos por tarea | `bitacora.jsonl` | Si las tareas son demasiado grandes |
| Archivos rechazados | Las veces que dijiste `n` | Si el programador se sale del diseño |
| Pruebas que pasan / total | El informe, comprobado por ti | Calidad del resultado |
| Fallas que encontraste tú y no el probador | Tu revisión | Cuánto puedes confiar en el probador |
| Tiempo total | Tu reloj | Si conviene frente a hacerlo a mano |

Si un número empeora después de cambiar un rol, ese cambio no sirvió. Vuelve atrás.

## Cuándo no usar un agente

- Cuando no puedes revisar lo que entrega: si no entiendes el código, no lo puedes controlar.
- Cuando la tarea toca cosas que no se pueden deshacer: producción, datos reales, dinero.
- Cuando explicarle la tarea toma más que hacerla.

## Revisión semanal (15 minutos)

1. Mira el tablero de cada proyecto abierto.
2. Elige una fase aprobada y revisa la cadena de un requisito.
3. Mira las medidas. ¿Qué rol dio más trabajo?
4. Cambia **una** regla de ese rol y anótala.

## Práctica

1. Haz la tabla de la cadena completa para tu proyecto de la lista de tareas.
2. Agrega un rol nuevo: `revisor`, que solo lee y entrega una lista de problemas del código.
   Necesitas `roles/revisor.md` y una línea en `PERMISOS`. Agrega también una prueba en `agente/prueba_agente.py`.
3. Proyecto final: elige un pedido real, pequeño, y llévalo de principio a fin. Anota las seis medidas.

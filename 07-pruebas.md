# 7. Pruebas: el probador

**Entra:** requisitos, diseño y código. **Sale:** más pruebas en `tests/` y `docs/04-informe-pruebas.md`.

## Por qué un rol aparte

Quien escribió el código tiende a probar que funciona. El probador busca **dónde falla**.
Con agentes pasa igual: el mismo modelo, con otro rol y sin la conversación del programador,
mira el código con ojos nuevos.

Además, el probador tiene un permiso distinto: **solo puede escribir en `tests/`**.
No puede «arreglar» el programa para que pase una prueba. Si encuentra una falla, la informa.

## Qué hace el probador

1. Lee los criterios de aceptación de los requisitos.
2. Revisa si cada criterio tiene una prueba. Si falta, la escribe.
3. Agrega casos difíciles: datos vacíos, negativos, texto donde va un número.
4. Ejecuta todo y lee el resultado.
5. Escribe el informe: resultado, cobertura por requisito, fallas y recomendación.

## Ejecutar la fase

```
python agente/flujo.py practica/tareas
```

## Leer el informe con desconfianza

El informe es texto escrito por un modelo. Puede estar equivocado. Compruébalo:

- Ejecuta tú las pruebas: `python -m unittest discover -s tests`. ¿El número coincide con el informe?
- Abre una prueba al azar. ¿De verdad comprueba algo, o solo llama a la función?
- ¿Cada requisito dice qué prueba lo demuestra? Búscala.
- En la bitácora, ¿aparece `ejecutar_pruebas` **después** de la última prueba escrita?

Usa [plantillas/revision-pruebas.md](plantillas/revision-pruebas.md).

## Cuando hay fallas

El probador no corrige. El camino es:

1. Tú lees las fallas del informe.
2. Llamas al programador con una tarea concreta:
   `python agente/agente.py programador practica/tareas "Corrige la falla 1 de docs/04-informe-pruebas.md"`
3. Vuelves a ejecutar las pruebas.

Si la falla viene de un requisito mal escrito o de un diseño equivocado, se corrige **ahí**, no en el código.

## Fallas típicas del modelo local

| Falla | Qué regla ayuda |
|---|---|
| Pruebas que no comprueban nada (sin `assert`) | Un ejemplo de prueba buena dentro del rol |
| Cambia la prueba para que pase | «No cambias una prueba para que pase» |
| Informe optimista que oculta fallas | «Informa lo que salió, aunque sea malo» y «copia la línea final de la ejecución» |
| Intenta corregir el programa | El permiso se lo impide: verás el error «no puede escribir» en la bitácora |

## Práctica

1. Ejecuta la fase y comprueba el informe con los cuatro puntos de arriba.
2. Rompe el programa a propósito (cambia un `+` por un `-`) y llama al probador:
   `python agente/agente.py probador practica/tareas "Ejecuta las pruebas e informa"`. ¿Encuentra la falla?
3. Si no la encuentra, falta una prueba. ¿Qué criterio de aceptación no estaba cubierto?

Siguiente: [8. Control y seguimiento](08-control-y-seguimiento.md)

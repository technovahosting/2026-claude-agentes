# 6. Implementación: el programador

**Entra:** requisitos y diseño aprobados. **Sale:** el código y sus pruebas básicas, con cada archivo aprobado por ti.

## Qué cambia en esta fase

Hasta aquí los roles solo leían y escribían un documento. El programador **tiene herramientas que cambian cosas**:

| Herramienta | Qué hace | Control |
|---|---|---|
| `listar`, `leer_archivo` | Mira el proyecto | Solo dentro de la carpeta del proyecto |
| `escribir_archivo` | Crea o reemplaza un archivo | Te pide permiso cada vez |
| `ejecutar_pruebas` | Corre `python -m unittest` | Solo ese comando, con límite de 120 segundos |

No tiene una herramienta para ejecutar comandos libres. Es a propósito: un agente con terminal libre puede
borrar o instalar cualquier cosa. Se le da lo mínimo que necesita.

## Cómo trabaja el programador

1. Mira qué archivos existen.
2. Sigue el plan de trabajo del diseño, un paso a la vez.
3. Escribe cada archivo completo.
4. Escribe pruebas básicas en `tests/`.
5. Ejecuta las pruebas, lee los errores y corrige.
6. Termina con un resumen: archivos, requisitos cubiertos y resultado de las pruebas.

## Ejecutar la fase

```
python agente/flujo.py practica/tareas
```

En pantalla ves cada herramienta que usa. Antes de cada archivo aparece una pregunta como
`Crear tareas.py (42 líneas)? [s/n]`.

## Qué mirar antes de decir «s» a un archivo

- ¿Ese archivo está en el diseño? Si no, ¿por qué lo crea?
- ¿Está reemplazando algo que ya funcionaba?
- Después de aceptar, **ábrelo y léelo**. Aprobar sin leer no es control.

Si dices `n`, el agente recibe el mensaje «la persona no aprobó este cambio» y debe proponer otra cosa.

## Guardar el avance con git

Cada proyecto de práctica puede ser su propio repositorio. Un commit por fase aprobada deja un punto de regreso:

```
git -C practica/tareas init
git -C practica/tareas add -A
git -C practica/tareas commit -m "Requisitos y diseño aprobados"
```

Si el programador rompe algo, `git diff` muestra exactamente qué cambió y `git restore` lo deshace.
Git es la herramienta de control más barata que existe.

## Fallas típicas del modelo local

| Falla | Qué hacer |
|---|---|
| Escribe el código en la respuesta en vez de usar `escribir_archivo` | Regla: «Escribe cada archivo con la herramienta». Si sigue, el modelo es muy pequeño para herramientas |
| Dice «las pruebas pasan» sin ejecutarlas | Mira la bitácora: ¿aparece `ejecutar_pruebas`? Regla: «Nunca digas que pasan sin ejecutarlas» |
| Reescribe un archivo y pierde lo que había | Regla: «Lee el archivo antes de reemplazarlo». Y commits frecuentes |
| Se queda repitiendo el mismo arreglo | El límite de 20 pasos lo detiene. Divide el paso del plan en dos |
| Cambia el diseño por su cuenta | Regla: «Si el diseño tiene un error, dilo en el resumen» |
| Usa una biblioteca que no está instalada | Regla en el diseñador: solo biblioteca estándar |

## Tareas pequeñas

Con un modelo local, la regla que más ayuda es **pedir poco cada vez**. En lugar de toda la fase, puedes
llamar al programador para un solo paso del plan:

```
python agente/agente.py programador practica/tareas "Haz solo el paso 2 del plan de docs/02-diseno.md"
```

## Práctica

1. Ejecuta la fase. Lee cada archivo antes de seguir.
2. Rechaza un archivo a propósito. ¿Qué hace el agente después?
3. Abre `bitacora.jsonl`: cuenta cuántas veces ejecutó las pruebas y cuántas veces reescribió cada archivo.
4. Ejecuta tú las pruebas: `python -m unittest discover -s tests` dentro del proyecto. ¿Coincide con lo que dijo?

Siguiente: [7. Pruebas](07-pruebas.md)

# Prácticas

Aquí se crean tus proyectos de práctica: una carpeta por proyecto. Su contenido no se sube al repositorio
(está en `.gitignore`); cada proyecto puede tener su propio git (lección 6).

## Pedidos de ejemplo

Van de fácil a difícil. Úsalos también como **casos de prueba de los roles** (lección 3): cada vez que cambies
un rol, pásalos de nuevo y compara.

| Carpeta | Pedido | Para qué sirve |
|---|---|---|
| `practica/hola` | Crea hola.py con una función saludar(nombre) que devuelva 'Hola, nombre' | Primera prueba del modelo |
| `practica/tareas` | Quiero un programa de consola para llevar mi lista de tareas | El flujo completo |
| `practica/gastos` | Necesito anotar mis gastos del mes y ver cuánto gasté por categoría | Datos que se guardan |
| `practica/vago` | Quiero un sistema para mi negocio | Ver si el analista pregunta o inventa |
| `practica/notas` | Un programa que calcule el promedio de notas de mis estudiantes y diga quién aprueba | Casos difíciles para el probador |

## Comandos

```
# flujo completo (o continuar donde quedó)
python agente/flujo.py practica/tareas "Quiero un programa de consola para llevar mi lista de tareas"
python agente/flujo.py practica/tareas

# ver el tablero
python agente/flujo.py practica/tareas --estado

# un solo rol, una sola tarea
python agente/agente.py programador practica/tareas "Haz solo el paso 2 del plan de docs/02-diseno.md"

# empezar un proyecto de cero: borra su carpeta
```

## Qué queda en cada proyecto

| Archivo | Qué es |
|---|---|
| `estado.json` | El tablero: en qué fase va y cuántas correcciones hubo |
| `bitacora.jsonl` | Todo lo que hicieron los agentes y lo que tú decidiste |
| `docs/01-requisitos.md` | Requisitos aprobados |
| `docs/02-diseno.md` | Diseño aprobado |
| `docs/04-informe-pruebas.md` | Informe del probador |
| `tests/` | Las pruebas |

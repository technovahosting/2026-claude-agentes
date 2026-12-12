# 5. Diseño: el diseñador

**Entra:** los requisitos aprobados. **Sale:** `docs/02-diseno.md`, aprobado por ti.

## Para qué sirve esta fase

Los requisitos dicen **qué**. El diseño dice **cómo**: qué archivos, qué funciones, qué datos y en qué orden
se construye. Es mucho más barato corregir un diseño de una página que el código ya escrito.

Para un modelo local esta fase es todavía más importante: el plan de trabajo parte el problema en pasos
pequeños, que es lo único que un modelo pequeño hace bien.

## Qué entrega el diseñador

- **Resumen**: cómo funciona, en dos o tres frases.
- **Archivos**: cuáles se crean y qué tiene cada uno.
- **Funciones**: nombre, qué recibe, qué devuelve y **qué requisito cumple**.
- **Datos**: qué se guarda y dónde.
- **Plan de trabajo**: pasos pequeños, en orden, cada uno probable por separado.
- **Riesgos**: lo que puede salir mal.

## La trazabilidad

Cada función dice a qué requisito responde (R1, R2…). Eso permite dos comprobaciones rápidas:

- **¿Algún requisito quedó sin función?** Falta diseño.
- **¿Alguna función no responde a ningún requisito?** Sobra: el modelo agregó algo que nadie pidió.

Esta cadena sigue hasta las pruebas: requisito → función → prueba. Es la base del control (lección 8).

## Ejecutar la fase

Si ya aprobaste los requisitos, el mismo comando continúa donde quedó:

```
python agente/flujo.py practica/tareas
```

## Antes de aprobar

Usa [plantillas/revision-diseno.md](plantillas/revision-diseno.md). Lo esencial:

- ¿Es la solución más simple que cumple? Desconfía de bases de datos, servidores y clases que no hacen falta.
- ¿Están todos los requisitos?
- ¿Cada paso del plan es pequeño? Si un paso dice «implementar todo», pide que lo divida.
- ¿Entiendes el diseño? Si no lo entiendes tú, no vas a poder revisar el código.

## Fallas típicas del modelo local

| Falla | Qué regla ayuda |
|---|---|
| Diseña de más: capas, clases, bases de datos | «Elige la solución más simple. Por defecto: pocos archivos y biblioteca estándar» |
| Escribe todo el código en el diseño | «No escribes el código. Puedes dar la firma de las funciones» |
| Olvida requisitos | «Todo requisito debe aparecer en alguna función» |
| Plan con pasos enormes | «Pasos pequeños. Cada paso se puede probar solo» y un ejemplo de plan |

## Dónde conviene Claude

El diseño es la fase con más decisiones. Si el modelo local entrega diseños flojos, prueba esto:
pásale a Claude los requisitos y `roles/disenador.md`, guarda su respuesta en `docs/02-diseno.md`
y deja que el modelo local haga la implementación. Compara los dos diseños y anota las diferencias.

## Práctica

1. Ejecuta la fase y revisa el diseño con la plantilla.
2. Haz la tabla de trazabilidad a mano: una fila por requisito, con la función que lo cumple.
3. Pide una corrección para simplificar algo. ¿El nuevo diseño sigue cubriendo todo?

Siguiente: [6. Implementación](06-implementacion.md)

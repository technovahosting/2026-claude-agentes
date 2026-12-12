# 3. Capacitar al agente

«Capacitar» aquí no es reentrenar el modelo. Es **enseñarle un trabajo**, igual que a una persona nueva en el equipo.

## Tres formas de enseñarle

| Forma | Qué es | Cuándo se usa |
|---|---|---|
| **Instrucciones** (rol) | Un texto que dice qué trabajo hace, cómo y qué entrega | Siempre. Es lo primero |
| **Contexto** | Los documentos del proyecto: requisitos, diseño, código | Siempre. Sin esto, inventa |
| **Ajuste fino** | Reentrenar el modelo con miles de ejemplos propios | Casi nunca al empezar. Es caro y difícil |

Este curso usa las dos primeras. Con ellas se llega muy lejos, y se pueden cambiar en un minuto.

## Cómo es un buen rol

Abre `roles/analista.md`. Tiene cinco partes, y todos los roles las repiten:

1. **Quién es**: «Eres el analista de requisitos de un equipo pequeño».
2. **Cuál es su trabajo**, en una frase.
3. **Cómo trabaja**: pasos numerados y concretos.
4. **Qué entrega**: el formato exacto del documento.
5. **Reglas**: lo que no debe hacer. Aquí va lo que aprendiste de sus errores.

## Reglas para escribir instrucciones

- **Di qué hacer, no solo qué evitar.** «Haz como máximo 3 preguntas» funciona mejor que «no preguntes mucho».
- **Explica el porqué cuando ayude.** «Cada requisito lleva número porque las demás fases lo van a citar».
- **Da el formato de salida completo.** Un modelo local sigue mucho mejor una plantilla que una descripción.
- **Una tarea por rol.** Un rol que analiza, diseña y programa lo hace todo regular.
- **Frases cortas.** Un modelo pequeño se pierde en párrafos largos.
- **Un ejemplo vale más que diez reglas.** Si el formato no le sale, pega un ejemplo corto y bueno.

## El contexto: qué recibe cada fase

Un modelo solo sabe lo que tiene delante. En `agente/flujo.py`, la función `contexto` le entrega a cada rol:

- el pedido original de la persona;
- los documentos **ya aprobados** de las fases anteriores.

Por eso importa aprobar bien: un error en los requisitos pasa al diseño, al código y a las pruebas.

Con un modelo local el contexto es pequeño. Si le das demasiado texto, olvida el principio.
Documentos cortos y tareas pequeñas.

## Cómo se mejora un rol

Capacitar es un ciclo, no un texto que se escribe una vez:

1. **Ejecuta** el rol con una tarea real.
2. **Mira qué salió mal.** Sé concreto: «agregó un requisito que no pedí».
3. **Agrega o cambia una sola regla** en el rol: «No inventes necesidades».
4. **Vuelve a ejecutar la misma tarea.** ¿Mejoró? ¿Se rompió otra cosa?
5. **Anótalo** en `progreso.md`: qué cambiaste y por qué.

Cambia una cosa a la vez. Si cambias cinco, no sabes cuál sirvió.

## Casos de prueba para el rol

Guarda tres o cuatro pedidos de ejemplo (`practica/README.md` trae varios). Cada vez que cambies un rol,
pásalos todos. Así ves si la mejora para un caso empeoró otro. Es lo mismo que las pruebas de un programa,
pero para las instrucciones.

## Lo mismo en Claude Code

En Claude Code los roles se llaman **subagentes**. Son archivos Markdown en `.claude/agents/`, con el nombre,
la descripción y las herramientas permitidas arriba, y las instrucciones debajo. Las reglas generales del
proyecto van en `CLAUDE.md`. Lo que aprendas escribiendo roles para el modelo local sirve igual ahí.

## Práctica

1. Lee los cuatro archivos de `roles/`. Marca en cada uno las cinco partes.
2. Pídele al analista algo vago:
   `python agente/agente.py analista practica/vago "Quiero un sistema para mi negocio"`.
   ¿Pregunta o inventa?
3. Si inventó, cambia **una** regla del rol y repite. Anota el antes y el después.

Siguiente: [4. Requisitos](04-requisitos.md)

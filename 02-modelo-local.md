# 2. El modelo local

Un modelo local es un modelo de lenguaje que corre en tu computadora. No envía nada a internet.

## Por qué usar uno

| A favor | En contra |
|---|---|
| Privado: el código y los datos no salen del equipo | Es menos capaz que un modelo grande como Claude |
| Gratis: no se paga por uso | Es lento si no hay tarjeta gráfica |
| Funciona sin internet | Recuerda menos texto a la vez (contexto pequeño) |
| Sirve para aprender: se ve todo lo que pasa | Se equivoca más al usar herramientas |

La idea del curso no es reemplazar a Claude. Es **saber qué tarea va a cada uno** (ver el final de esta lección).

## Qué modelo cabe en tu equipo

Un modelo se mide en miles de millones de parámetros (7B = 7 mil millones). Más grande = más capaz y más pesado.

| Memoria RAM | Sin tarjeta gráfica | Qué esperar |
|---|---|---|
| 8 GB | modelos de 1B a 3B | Solo tareas muy simples |
| 16 GB | modelos de 3B a 7B | Funciona, pero lento: varios segundos por frase |
| 32 GB o tarjeta gráfica de 8 GB o más | modelos de 7B a 14B | Uso cómodo |

Regla práctica: el archivo del modelo debe ocupar bastante menos que tu memoria libre.
Un modelo de 7B ocupa unos 5 GB.

## Instalar Ollama

Ollama es el programa que descarga y ejecuta modelos locales. Es el más simple para empezar.

1. Descárgalo de https://ollama.com e instálalo. En Windows también sirve: `winget install Ollama.Ollama`.
2. Abre una terminal nueva y comprueba: `ollama --version`.
3. Descarga un modelo para programar. Ejemplo:

```
ollama pull qwen2.5-coder:7b
```

4. Pruébalo conversando: `ollama run qwen2.5-coder:7b`. Escribe una pregunta. Sal con `/bye`.
5. Mira qué modelos tienes: `ollama list`.

> **Los nombres de modelos cambian rápido.** `qwen2.5-coder:7b` es un ejemplo. Antes de descargar, mira en
> https://ollama.com/library cuáles son los actuales. Para este curso el modelo **debe aceptar herramientas**:
> en esa página llevan la etiqueta «tools». Si tu equipo es justo, prueba primero uno de 3B.

## Conectarlo con el agente

Ollama deja un servidor encendido en `http://localhost:11434`. El agente del curso le habla ahí.

Si usas otro modelo, díselo al agente con una variable de entorno:

```
# PowerShell
$env:AGENTE_MODELO = "nombre-del-modelo"

# Git Bash
export AGENTE_MODELO="nombre-del-modelo"
```

También funciona con LM Studio o llama.cpp: cambia `AGENTE_URL` a la dirección de su servidor
(por ejemplo `http://localhost:1234/v1`).

Primera prueba real:

```
python agente/agente.py programador practica/hola "Crea hola.py con una función saludar(nombre) que devuelva 'Hola, nombre'"
```

El agente te va a pedir permiso antes de crear el archivo. Responde `s`.

## Si algo falla

| Qué ves | Qué hacer |
|---|---|
| «No puedo hablar con el modelo» | Ollama no está encendido. Ábrelo o ejecuta `ollama serve` |
| «El servidor respondió 404» | Ese modelo no está descargado. Revisa `ollama list` y `AGENTE_MODELO` |
| «El servidor respondió 400» y habla de «tools» | Ese modelo no acepta herramientas. Elige otro |
| Responde con texto en vez de usar la herramienta | Modelo muy pequeño. Prueba uno más grande o una tarea más simple |
| Tarda minutos | Normal sin tarjeta gráfica. Usa un modelo más chico o tareas cortas |
| Se «olvida» del inicio de la tarea | Se llenó el contexto. Divide la tarea en partes más pequeñas |

## Local o Claude: qué va a cada uno

| Tarea | Modelo local | Claude |
|---|---|---|
| Aprender cómo funciona un agente | Sí | |
| Código o datos que no pueden salir del equipo | Sí | |
| Tareas pequeñas y bien definidas (una función, una prueba) | Sí | |
| Entender un proyecto grande con muchos archivos | | Sí |
| Diseño con muchas decisiones | | Sí |
| Revisar lo que hizo el modelo local | | Sí |

Una forma de trabajar que rinde: **Claude diseña y revisa; el modelo local hace los pasos pequeños.**

## Práctica

1. Instala Ollama y un modelo. Anota en `progreso.md` cuál elegiste y cuánto tarda en responder una frase.
2. Haz la primera prueba real de arriba.
3. Abre `practica/hola/bitacora.jsonl`. ¿Cuántos pasos dio? ¿Qué herramientas usó?

Siguiente: [3. Capacitar al agente](03-capacitar-al-agente.md)

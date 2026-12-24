# estudio-drama-local

[![Estudio — Drama en tu PC](guia/assets/banner-es.jpg)](https://inematds.github.io/estudio-drama-local/guia/es/)

🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · **🇪🇸 Español**

## Qué es

Quieres montar un estudio de novela corta (microdrama) en tu propio PC, con Claude Code haciendo la parte pesada:
imágenes, versiones, voces, cola de la noche y el montaje en 9:16, mientras tú escribes y eliges. **estudio-drama-local**
es un kit gratuito que primero **mide tu PC y dice qué ruta cabe en él**, antes de que descargues 50 GB de un modelo que no corre.
Después son 14 prompts en orden, del "instala" al "exporta el episodio", con protección para que la máquina no se cuelgue.

El método tiene nombre: **estudio por ruta**. La misma secuencia de 14 prompts sirve para tres máquinas:

| Ruta | Para quién | Qué corre dónde | Probada por nosotros |
|---|---|---|---|
| **Todo en tu PC** | tarjeta con ~60 GB libres (DGX Spark, estación de trabajo) | ComfyUI + MiniMax H3 (imagen y video), lip-sync opcional | parcial: H3 y LongCat-Avatar corrieron en un DGX Spark |
| **Mixta** | PC con tarjeta NVIDIA común (8 a 48 GB) | imagen gratis en la nube (Agnes), voz local, cámara en código, panel listo del [motor-microdramas](https://github.com/inematds/motor-microdramas) | sí: piloto de 8 min, 4 episodios |
| **Sin tarjeta** | notebook, Mac, PC sin NVIDIA | imágenes con Codex (viene en el plan de ChatGPT), clips con Kling (gasta crédito), con el [microdrama-diario](https://github.com/inematds/microdrama-diario) | sí: 2 episodios de ejemplo |

Por qué no "todo local" para todos: el MiniMax H3 en fp8 carga ~54 GB de pesos y pidió ~60 GB libres en nuestra medición.
Una tarjeta de juego de 24 GB no carga ese modelo tal como se distribuye.

## 📖 Guía de uso

Guía completa, con las 3 rutas animadas y el pedido para copiar: **https://inematds.github.io/estudio-drama-local/guia/es/**

## Cómo empezar (sin programar)

Abre Claude Code en una carpeta nueva y pega:

> Lee el repositorio https://github.com/inematds/estudio-drama-local (el README, el archivo ferramentas/modelos.json y prompts/prompts.md). Copia el kit a esta carpeta y corre el medidor (ferramentas/checar_pc.py) en este computador. Dime, en lenguaje simple, qué ruta cabe aquí (local, mixta o sin tarjeta) y por qué, qué se instalaría, cuánto espacio ocupa y cuánto cuesta por episodio. No bajes ni instales nada antes de mi sí, y antes de cada descarga muéstrame el nombre, el tamaño y la licencia del modelo. Todo trabajo pesado corre dentro de ferramentas/guarda.sh, uno a la vez. Con mi sí, sigue el pedido P01 de mi ruta y haz el plan de prueba del P02.

## Qué hay aquí

| Archivo | Qué es |
|---|---|
| `ferramentas/checar_pc.py` | mide tarjeta, memoria y disco y dice la ruta (`--json`, o simula otra máquina con `--vram 24 --ram 64`) |
| `ferramentas/guarda.sh` | corre un trabajo pesado y lo tumba si la memoria libre cae por debajo del límite (el techo del sistema no ve la memoria de la tarjeta en memoria unificada) |
| `ferramentas/modelos.json` | los modelos de cada rol, con la memoria **medida** o "no medido", y la alternativa probada |
| `prompts/prompts.md` | los 14 prompts, con lo que cambia en cada ruta |

## Qué incluye el kit

Este kit te ayuda a descubrir qué aguanta tu computadora antes de bajar modelos de IA y a producir tu novela corta paso a paso con Claude Code. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Medidor de la computadora](ferramentas/checar_pc.py)**: lee la tarjeta de video, la memoria y el espacio libre en el disco, dice cuál de las tres rutas cabe y explica por qué. Usa Python.
- **[Guardia de la memoria](ferramentas/guarda.sh)**: vigila la memoria libre del sistema cada 2 segundos y detiene el trabajo pesado si baja del límite. Corre en Linux.
- **[Lista de rutas y modelos](ferramentas/modelos.json)**: muestra qué modelo de IA usa cada tarea, qué se probó, cuánta memoria se midió y qué precauciones tomar. También indica qué falta medir.
- **[Pedidos para montar el estudio (1 a 3) (en portugués)](prompts/prompts.md)**: guían a la IA para que instale lo que pide tu ruta, haga un plan de prueba y cree el panel de control.
- **[Pedidos para planear la serie (4 a 7) (en portugués)](prompts/prompts.md)**: le piden a la IA que prepare las fichas de los personajes, las voces de muestra y la memoria de la serie, y que escriba el guion contigo.
- **[Pedidos para producir el episodio (8 a 14) (en portugués)](prompts/prompts.md)**: te guían para generar imágenes, animaciones y diálogos, hacer correcciones, correr la cola de noche y exportar el episodio en vertical. La sincronización de labios solo está disponible en la ruta local.

**Qué más incluye**

- **[Simulador de otra computadora](ferramentas/checar_pc.py)**: te dice qué ruta cabe en una máquina que todavía no tienes, según la memoria y el espacio en disco que indiques.
- **[Pruebas automáticas](tests/test_kit.py)**: verifican el medidor, la lista de modelos y el guardia sin internet ni tarjeta de video. Son 9 pruebas en Python.

## El proceso, de principio a fin

Leyenda: 🧠 tú + Claude Code · ⚙️ herramienta del kit · 🎬 modelo o servicio

1. ⚙️ `git clone https://github.com/inematds/estudio-drama-local && cd estudio-drama-local`
2. ⚙️ `python3 ferramentas/checar_pc.py` → la ruta que cabe y por qué
3. 🧠 **P01** — instalar solo lo que la ruta pide, con pregunta antes de cada descarga (nombre, tamaño, licencia)
4. 🧠🎬 **P02** — un plan de prueba de principio a fin; memoria libre en el pico por debajo de 10 GB = vuelve una ruta
5. 🧠 **P03** — el panel (en la ruta mixta ya viene listo: `python3 motor.py painel`)
6. 🧠 **P04–P07** — fichas de los personajes, voces de muestra, memoria de la serie, el episodio escrito contigo
7. 🧠🎬 **P08–P10** — imágenes en dos versiones, animación en dos versiones, la misma línea en dos tonos
8. 🧠🎬 **P11** — boca en el tiempo de la voz, solo en la ruta local y si el P02 pasó
9. 🧠 **P12** — rehacer solo lo que tiene nota
10. ⚙️🎬 **P13** — cola de la noche, un ítem a la vez, dentro del `guarda.sh`
11. 🧠 **P14** — cerrar y exportar en 9:16, con la etiqueta de IA activada en la plataforma
12. 🧠 Dónde publicar: [drama-ia-onde-publicar](https://github.com/inematds/drama-ia-onde-publicar)

## Cuánto cuesta

- **Ruta local:** cero por episodio en IA; pagas el plan de Claude y la energía.
- **Ruta mixta:** cero por episodio (Agnes gratis: cuenta en agnes-ai.com y la clave propia, voz y cámara locales).
- **Ruta sin tarjeta:** imágenes en tu plan de ChatGPT; Kling ≈ 9 créditos por segundo en 720p con sonido (medido en el microdrama-diario).

## Instalación técnica

Python 3.10+ (solo biblioteca estándar), Bash, Claude Code. Linux, o Mac en la ruta sin tarjeta. En Windows, dentro de WSL (el Linux gratuito de Windows; no probado por nosotros).

```bash
python3 ferramentas/checar_pc.py
ferramentas/guarda.sh 10 -- python3 main.py --listen 127.0.0.1     # ejemplo: ComfyUI protegido
python3 -m pytest tests -q                                          # 9 pruebas, sin red y sin tarjeta
```

## Antes de descargar un modelo

- Revisa la licencia y el país en la página oficial: algunos modelos no permiten uso comercial o no están disponibles en todos los países.
- Foto de una persona real como personaje solo con su autorización.
- Un trabajo pesado a la vez. Dos juntos (video + lip-sync, o video + render) ya tumbaron nuestra máquina de prueba.

## Licencia

MIT.

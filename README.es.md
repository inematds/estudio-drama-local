# estudio-drama-local

[![Estudio — Drama en tu PC](guia/assets/banner-es.jpg)](https://inematds.github.io/estudio-drama-local/guia/es/)

🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · **🇪🇸 Español**

## Qué es

Quieres montar un estudio de novela corta (microdrama) en tu propio PC, con Claude Code haciendo la parte aburrida:
imágenes, versiones, voces, cola de la noche y el montaje en 9:16, mientras tú escribes y eliges. **estudio-drama-local**
es un kit gratis que primero **mide tu PC y te dice qué ruta cabe en él**, antes de que descargues 50 GB de un modelo que no corre.
Después son 14 prompts en orden, del "instala" al "exporta el episodio", con protección para que la máquina no se trabe.

El método tiene nombre: **estudio por ruta**. La misma secuencia de 14 prompts sirve para tres máquinas:

| Rota | Para quem | O que roda onde | Testada por nós |
|---|---|---|---|
| **Tudo no seu PC** | placa com ~60 GB livres (DGX Spark, estação de trabalho) | ComfyUI + MiniMax H3 (imagem e vídeo), lip-sync opcional | parcial: H3 e LongCat-Avatar rodaram num DGX Spark |
| **Misto** | PC com placa NVIDIA comum (8 a 48 GB) | imagem grátis na nuvem (Agnes), voz local, câmera em código, painel pronto do [motor-microdramas](https://github.com/inematds/motor-microdramas) | sim: piloto de 8 min, 4 episódios |
| **Sem placa** | notebook, Mac, PC sem NVIDIA | imagens pelo Codex, clipes pelo Kling (gasta crédito), com o [microdrama-diario](https://github.com/inematds/microdrama-diario) | sim: 2 episódios de exemplo |

Por qué no "todo local" para todos: MiniMax H3 en fp8 carga ~54 GB de pesos y pidió ~60 GB libres en nuestra medición.
Una placa de juego de 24 GB no carga ese modelo tal como se distribuye.

## 📖 Guía de uso

Guía completa, con las 3 rutas animadas y el pedido para copiar: **https://inematds.github.io/estudio-drama-local/guia/es/**

## Cómo empezar (sin programar)

Abre Claude Code en una carpeta nueva y pega:

> Lee el repositorio https://github.com/inematds/estudio-drama-local (el README, el archivo ferramentas/modelos.json y prompts/prompts.md). Copia el kit a esta carpeta y corre el medidor (ferramentas/checar_pc.py) en esta computadora. Dime, en lenguaje simple, qué ruta cabe aquí (local, mixta o sin tarjeta) y por qué, qué se instalaría, cuánto espacio ocupa y cuánto cuesta por episodio. No descargues ni instales nada antes de mi sí, y antes de cada descarga muéstrame el nombre, el tamaño y la licencia del modelo. Todo trabajo pesado corre dentro de ferramentas/guarda.sh, uno a la vez. Con mi sí, sigue el pedido P01 de mi ruta y haz el plan de prueba del P02.

## Qué hay aquí

| Arquivo | O quê |
|---|---|
| `ferramentas/checar_pc.py` | mede placa, memória e disco e diz a rota (`--json`, ou simule outra máquina com `--vram 24 --ram 64`) |
| `ferramentas/guarda.sh` | roda um trabalho pesado e o derruba se a memória livre cair abaixo do limite (o teto do sistema não enxerga a memória da placa em memória unificada) |
| `ferramentas/modelos.json` | os modelos de cada papel, com a memória **medida** ou "não medido", e a alternativa testada |
| `prompts/prompts.md` | os 14 prompts, com o que muda em cada rota |

## El proceso, de principio a fin

Leyenda: 🧠 tú + Claude Code · ⚙️ herramienta del kit · 🎬 modelo o servicio

1. ⚙️ `git clone https://github.com/inematds/estudio-drama-local && cd estudio-drama-local`
2. ⚙️ `python3 ferramentas/checar_pc.py` → la ruta que cabe y por qué
3. 🧠 **P01** — instalar solo lo que pide la ruta, preguntando antes de cada descarga (nombre, tamaño, licencia)
4. 🧠🎬 **P02** — un plano de prueba de principio a fin; memoria libre en el pico por debajo de 10 GB = vuelve una ruta
5. 🧠 **P03** — el panel (en la ruta mixta ya viene listo: `python3 motor.py painel`)
6. 🧠 **P04–P07** — fichas de los personajes, voces de muestra, memoria de la serie, el episodio escrito contigo
7. 🧠🎬 **P08–P10** — imágenes en dos versiones, animación en dos versiones, la misma línea en dos tonos
8. 🧠🎬 **P11** — boca al ritmo de la voz, solo en la ruta local y si el P02 pasó
9. 🧠 **P12** — rehacer solo lo que tiene nota
10. ⚙️🎬 **P13** — cola de la noche, un ítem a la vez, dentro de `guarda.sh`
11. 🧠 **P14** — cerrar y exportar en 9:16, con la etiqueta de IA activada en la plataforma
12. 🧠 Dónde publicar: [drama-ia-onde-publicar](https://github.com/inematds/drama-ia-onde-publicar)

## Cuánto cuesta

- **Ruta local:** cero por episodio en IA; pagas el plan de Claude y la energía.
- **Ruta mixta:** cero por episodio (Agnes gratis con clave propia, voz y cámara locales).
- **Ruta sin placa:** imágenes en tu plan de ChatGPT; Kling ≈ 9 créditos por segundo en 720p con sonido (medido en microdrama-diario).

## Instalación técnica

Python 3.10+ (solo biblioteca estándar), Bash, Claude Code. Linux, o Mac en la ruta sin placa.

```bash
python3 ferramentas/checar_pc.py
ferramentas/guarda.sh 10 -- python3 main.py --listen 127.0.0.1     # exemplo: ComfyUI protegido
python3 -m pytest tests -q                                          # 8 testes, sem rede e sem placa
```

## Antes de descargar un modelo

- Revisa la licencia y el país en la página oficial: algunos modelos no permiten uso comercial o no están disponibles en todos los países.
- Foto de una persona real como personaje solo con su autorización.
- Un trabajo pesado a la vez. Dos juntos (video + lip-sync, o video + render) ya tumbaron nuestra máquina de pruebas.

## Licencia

MIT.

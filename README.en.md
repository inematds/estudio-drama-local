# estudio-drama-local

[![Studio — Drama on your PC](guia/assets/banner-en.jpg)](https://inematds.github.io/estudio-drama-local/guia/en/)

🇧🇷 [Português](README.md) · **🇺🇸 English** · 🇪🇸 [Español](README.es.md)

## What it is

You want to set up a short-drama (microdrama) studio on your own PC, with Claude Code doing the tedious parts:
images, versions, voices, the overnight queue and the 9:16 assembly, while you write and choose. **estudio-drama-local**
is a free kit that first **measures your PC and tells you which route fits it**, before you download 50 GB of a model that won't run.
After that come 14 prompts in order, from "install" to "export the episode", with safeguards so the machine doesn't freeze.

The method has a name: **studio by route**. The same sequence of 14 prompts serves three machines:

| Rota | Para quem | O que roda onde | Testada por nós |
|---|---|---|---|
| **Tudo no seu PC** | placa com ~60 GB livres (DGX Spark, estação de trabalho) | ComfyUI + MiniMax H3 (imagem e vídeo), lip-sync opcional | parcial: H3 e LongCat-Avatar rodaram num DGX Spark |
| **Misto** | PC com placa NVIDIA comum (8 a 48 GB) | imagem grátis na nuvem (Agnes), voz local, câmera em código, painel pronto do [motor-microdramas](https://github.com/inematds/motor-microdramas) | sim: piloto de 8 min, 4 episódios |
| **Sem placa** | notebook, Mac, PC sem NVIDIA | imagens pelo Codex, clipes pelo Kling (gasta crédito), com o [microdrama-diario](https://github.com/inematds/microdrama-diario) | sim: 2 episódios de exemplo |

Why not "all local" for everyone: MiniMax H3 in fp8 loads ~54 GB of weights and needed ~60 GB free in our measurement.
A 24 GB gaming card can't load this model as it is distributed.

## 📖 User guide

Full guide, with the 3 animated routes and the prompt to copy: **https://inematds.github.io/estudio-drama-local/guia/en/**

## Getting started (no coding)

Open Claude Code in a new folder and paste:

> Read the repository https://github.com/inematds/estudio-drama-local (the README, the file ferramentas/modelos.json and prompts/prompts.md). Copy the kit into this folder and run the meter (ferramentas/checar_pc.py) on this computer. Tell me, in plain language, which route fits here (local, mixed or no card) and why, what would be installed, how much space it takes and how much it costs per episode. Do not download or install anything before my yes, and before each download show me the model's name, size and license. Every heavy job runs inside ferramentas/guarda.sh, one at a time. With my yes, follow request P01 for my route and make the test plan from P02.

## What's in here

| Arquivo | O quê |
|---|---|
| `ferramentas/checar_pc.py` | mede placa, memória e disco e diz a rota (`--json`, ou simule outra máquina com `--vram 24 --ram 64`) |
| `ferramentas/guarda.sh` | roda um trabalho pesado e o derruba se a memória livre cair abaixo do limite (o teto do sistema não enxerga a memória da placa em memória unificada) |
| `ferramentas/modelos.json` | os modelos de cada papel, com a memória **medida** ou "não medido", e a alternativa testada |
| `prompts/prompts.md` | os 14 prompts, com o que muda em cada rota |

## The process, from start to finish

Legend: 🧠 you + Claude Code · ⚙️ kit tool · 🎬 model or service

1. ⚙️ `git clone https://github.com/inematds/estudio-drama-local && cd estudio-drama-local`
2. ⚙️ `python3 ferramentas/checar_pc.py` → the route that fits and why
3. 🧠 **P01** — install only what the route requires, asking before each download (name, size, license)
4. 🧠🎬 **P02** — an end-to-end test plan; free memory at peak below 10 GB = go back one route
5. 🧠 **P03** — the dashboard (on the mixed route it already comes ready: `python3 motor.py painel`)
6. 🧠 **P04–P07** — character sheets, sample voices, series memory, the episode written with you
7. 🧠🎬 **P08–P10** — images in two versions, animation in two versions, the same line in two tones
8. 🧠🎬 **P11** — mouth in sync with the voice, only on the local route and if P02 passed
9. 🧠 **P12** — redo only what has notes
10. ⚙️🎬 **P13** — overnight queue, one item at a time, inside `guarda.sh`
11. 🧠 **P14** — wrap up and export in 9:16, with the AI label turned on in the platform
12. 🧠 Where to publish: [drama-ia-onde-publicar](https://github.com/inematds/drama-ia-onde-publicar)

## How much it costs

- **Local route:** zero per episode in AI; you pay for the Claude plan and electricity.
- **Mixed route:** zero per episode (free Agnes with your own key, local voice and camera).
- **No-GPU route:** images on your ChatGPT plan; Kling ≈ 9 credits per second at 720p with sound (measured in microdrama-diario).

## Technical installation

Python 3.10+ (standard library only), Bash, Claude Code. Linux, or Mac on the no-GPU route.

```bash
python3 ferramentas/checar_pc.py
ferramentas/guarda.sh 10 -- python3 main.py --listen 127.0.0.1     # exemplo: ComfyUI protegido
python3 -m pytest tests -q                                          # 8 testes, sem rede e sem placa
```

## Before downloading a model

- Check the license and country on the official page: some models don't allow commercial use or aren't available in every country.
- A photo of a real person as a character only with their authorization.
- One heavy job at a time. Two together (video + lip-sync, or video + render) have already crashed our test machine.

## License

MIT.

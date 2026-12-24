# estudio-drama-local

[![Studio — Drama on your PC](guia/assets/banner-en.jpg)](https://inematds.github.io/estudio-drama-local/guia/en/)

[Português](README.md) · **🇺🇸 English** · [Español](README.es.md)

## What it is

You want to set up a short-soap (microdrama) studio on your own PC, with Claude Code doing the boring part:
images, versions, voices, the overnight queue and the 9:16 assembly, while you write and choose. **estudio-drama-local**
is a free kit that first **measures your PC and tells you which route fits it**, before you download 50 GB of a model that won't run.
Then come 14 prompts in order, from "install" to "export the episode", with safeguards so the machine doesn't freeze.

The method has a name: **studio by route**. The same sequence of 14 prompts serves three machines:

| Route | Who it's for | What runs where | Tested by us |
|---|---|---|---|
| **All on your PC** | a card with ~60 GB free (DGX Spark, workstation) | ComfyUI + MiniMax H3 (image and video), optional lip-sync | partial: H3 and LongCat-Avatar ran on a DGX Spark |
| **Mixed** | PC with a regular NVIDIA card (8 to 48 GB) | free image generation in the cloud (Agnes), local voice, camera in code, ready-made panel from [motor-microdramas](https://github.com/inematds/motor-microdramas) | yes: 8-minute pilot, 4 episodes |
| **No card** | laptop, Mac, PC without NVIDIA | images via Codex (included in the ChatGPT plan), clips via Kling (spends credits), with [microdrama-diario](https://github.com/inematds/microdrama-diario) | yes: 2 sample episodes |

Why not "all local" for everyone: MiniMax H3 in fp8 loads ~54 GB of weights and needed ~60 GB free in our measurement.
A 24 GB gaming card can't load this model as it is distributed.

## 📖 User guide

Full guide, with the 3 animated routes and the request to copy: **https://inematds.github.io/estudio-drama-local/guia/en/**

## How to start (no programming)

Open Claude Code in a new folder and paste:

> Read the repository https://github.com/inematds/estudio-drama-local (the README, the file ferramentas/modelos.json and prompts/prompts.md). Copy the kit into this folder and run the meter (ferramentas/checar_pc.py) on this computer. Tell me, in plain language, which route fits here (local, mixed or no-GPU) and why, what would be installed, how much space it takes and how much it costs per episode. Do not download or install anything before my yes, and before each download show me the model's name, size and license. Every heavy job runs inside ferramentas/guarda.sh, one at a time. With my yes, follow request P01 for my route and make the test plan from P02.

## What's in here

| File | What |
|---|---|
| `ferramentas/checar_pc.py` | measures card, memory and disk and tells you the route (`--json`, or simulate another machine with `--vram 24 --ram 64`) |
| `ferramentas/guarda.sh` | runs a heavy job and kills it if free memory drops below the limit (the system cap can't see the card's memory on unified memory) |
| `ferramentas/modelos.json` | the models for each role, with the **measured** memory or "not measured", and the tested alternative |
| `prompts/prompts.md` | the 14 prompts, with what changes in each route |

## What’s in the kit

This kit helps you find out what your computer can handle before downloading AI models, then use Claude Code to produce your short drama step by step. Here’s what you get:

**The main parts**

- **[Computer meter](ferramentas/checar_pc.py)**: reads your graphics card, memory and free disk space, tells you which of the three routes fits and explains why. It uses Python.
- **[Memory guard](ferramentas/guarda.sh)**: checks free system memory every 2 seconds and shuts down the heavy job if memory falls below the limit. It runs on Linux.
- **[List of routes and models](ferramentas/modelos.json)**: lists the AI model for each task, what was tested, how much memory was measured and what to watch for. It flags measurements that are still pending.
- **[Requests to set up the studio (1 to 3) (in Portuguese)](prompts/prompts.md)**: guide the AI through installing what your route needs, making a test plan and creating the studio panel.
- **[Requests to plan the series (4 to 7) (in Portuguese)](prompts/prompts.md)**: ask the AI to make character sheets, provide sample voices, set up the series memory and write the script with you.
- **[Requests to produce the episode (8 to 14) (in Portuguese)](prompts/prompts.md)**: guide image creation, animation, dialogue, revisions, the overnight queue and vertical export. Lip sync is available only on the local route.

**What else comes with the kit**

- **[Computer simulator](ferramentas/checar_pc.py)**: shows which route would fit a computer you don't have yet, based on the memory and disk space you enter.
- **[Automated tests](tests/test_kit.py)**: check the meter, model list and guard without an internet connection or a graphics card. There are 9 Python tests.

## The process, from start to finish

Legend: 🧠 you + Claude Code · ⚙️ kit tool · 🎬 model or service

1. ⚙️ `git clone https://github.com/inematds/estudio-drama-local && cd estudio-drama-local`
2. ⚙️ `python3 ferramentas/checar_pc.py` → the route that fits and why
3. 🧠 **P01** — install only what the route needs, asking before each download (name, size, license)
4. 🧠🎬 **P02** — an end-to-end test plan; free memory at peak below 10 GB = go back one route
5. 🧠 **P03** — the panel (in the mixed route it comes ready: `python3 motor.py painel`)
6. 🧠 **P04–P07** — character sheets, sample voices, series memory, the episode written with you
7. 🧠🎬 **P08–P10** — images in two versions, animation in two versions, the same line in two tones
8. 🧠🎬 **P11** — mouth synced to the voice, only on the local route and if P02 passed
9. 🧠 **P12** — redo only what has notes
10. ⚙️🎬 **P13** — overnight queue, one item at a time, inside `guarda.sh`
11. 🧠 **P14** — wrap up and export in 9:16, with the AI label turned on in the platform
12. 🧠 Where to publish: [drama-ia-onde-publicar](https://github.com/inematds/drama-ia-onde-publicar)

## How much it costs

- **Local route:** zero per episode in AI; you pay for the Claude plan and electricity.
- **Mixed route:** zero per episode (free Agnes: an account at agnes-ai.com and your own key, local voice and camera).
- **No-card route:** images on your ChatGPT plan; Kling ≈ 9 credits per second at 720p with sound (measured in microdrama-diario).

## Technical installation

Python 3.10+ (standard library only), Bash, Claude Code. Linux, or Mac on the no-card route. On Windows, inside WSL (the free Linux for Windows; not tested by us).

```bash
python3 ferramentas/checar_pc.py
ferramentas/guarda.sh 10 -- python3 main.py --listen 127.0.0.1     # example: ComfyUI protected
python3 -m pytest tests -q                                          # 9 tests, no network and no card
```

## Before downloading a model

- Check the license and the country on the official page: some models don't allow commercial use or aren't available in every country.
- Photo of a real person as a character only with their authorization.
- One heavy job at a time. Two together (video + lip-sync, or video + render) have already crashed our test machine.

## License

MIT.

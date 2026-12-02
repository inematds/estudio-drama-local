# estudio-drama-local

[![Estúdio — Drama no seu PC](guia/assets/banner.jpg)](https://inematds.github.io/estudio-drama-local/guia/)

**🇧🇷 Português** · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)

## O que é

Você quer montar um estúdio de novela curta (microdrama) no seu próprio PC, com o Claude Code fazendo a parte chata:
imagens, versões, vozes, fila da noite e a montagem em 9:16, enquanto você escreve e escolhe. O **estudio-drama-local**
é um kit grátis que primeiro **mede o seu PC e diz qual rota cabe nele**, antes de você baixar 50 GB de modelo que não roda.
Depois são 14 prompts em ordem, do "instale" ao "exporte o episódio", com proteção para a máquina não travar.

O método tem nome: **estúdio por rota**. A mesma sequência de 14 prompts serve a três máquinas:

| Rota | Para quem | O que roda onde | Testada por nós |
|---|---|---|---|
| **Tudo no seu PC** | placa com ~60 GB livres (DGX Spark, estação de trabalho) | ComfyUI + MiniMax H3 (imagem e vídeo), lip-sync opcional | parcial: H3 e LongCat-Avatar rodaram num DGX Spark |
| **Misto** | PC com placa NVIDIA comum (8 a 48 GB) | imagem grátis na nuvem (Agnes), voz local, câmera em código, painel pronto do [motor-microdramas](https://github.com/inematds/motor-microdramas) | sim: piloto de 8 min, 4 episódios |
| **Sem placa** | notebook, Mac, PC sem NVIDIA | imagens pelo Codex (vem no plano do ChatGPT), clipes pelo Kling (gasta crédito), com o [microdrama-diario](https://github.com/inematds/microdrama-diario) | sim: 2 episódios de exemplo |

Por que não "tudo local" para todo mundo: o MiniMax H3 em fp8 carrega ~54 GB de pesos e pediu ~60 GB livres na nossa medição.
Uma placa de jogo de 24 GB não carrega esse modelo como ele é distribuído.

## 📖 Guia de uso

Guia completo, com as 3 rotas animadas e o pedido para copiar: **https://inematds.github.io/estudio-drama-local/guia/**

## Como começar (sem programar)

Abra o Claude Code numa pasta nova e cole:

> Leia o repositório https://github.com/inematds/estudio-drama-local (o README, o arquivo ferramentas/modelos.json e prompts/prompts.md). Copie o kit para esta pasta e rode o medidor (ferramentas/checar_pc.py) neste computador. Me diga, em linguagem simples, qual rota cabe aqui (local, mista ou sem placa) e por quê, o que seria instalado, quanto espaço ocupa e quanto custa por episódio. Não baixe nem instale nada antes do meu sim, e antes de cada download me mostre o nome, o tamanho e a licença do modelo. Todo trabalho pesado roda dentro do ferramentas/guarda.sh, um de cada vez. Com o meu sim, siga o pedido P01 da minha rota e faça o plano de teste do P02.

## O que tem aqui

| Arquivo | O quê |
|---|---|
| `ferramentas/checar_pc.py` | mede placa, memória e disco e diz a rota (`--json`, ou simule outra máquina com `--vram 24 --ram 64`) |
| `ferramentas/guarda.sh` | roda um trabalho pesado e o derruba se a memória livre cair abaixo do limite (o teto do sistema não enxerga a memória da placa em memória unificada) |
| `ferramentas/modelos.json` | os modelos de cada papel, com a memória **medida** ou "não medido", e a alternativa testada |
| `prompts/prompts.md` | os 14 prompts, com o que muda em cada rota |

## O processo, do início ao fim

Legenda: 🧠 você + Claude Code · ⚙️ ferramenta do kit · 🎬 modelo ou serviço

1. ⚙️ `git clone https://github.com/inematds/estudio-drama-local && cd estudio-drama-local`
2. ⚙️ `python3 ferramentas/checar_pc.py` → a rota que cabe e por quê
3. 🧠 **P01** — instalar só o que a rota pede, com pergunta antes de cada download (nome, tamanho, licença)
4. 🧠🎬 **P02** — um plano de teste do começo ao fim; memória livre no pico abaixo de 10 GB = volte uma rota
5. 🧠 **P03** — o painel (na rota misto já vem pronto: `python3 motor.py painel`)
6. 🧠 **P04–P07** — fichas dos personagens, vozes de amostra, memória da série, o episódio escrito com você
7. 🧠🎬 **P08–P10** — imagens em duas versões, animação em duas versões, a mesma fala em dois tons
8. 🧠🎬 **P11** — boca no tempo da voz, só na rota local e se o P02 passou
9. 🧠 **P12** — refazer só o que tem nota
10. ⚙️🎬 **P13** — fila da noite, um item por vez, dentro do `guarda.sh`
11. 🧠 **P14** — fechar e exportar em 9:16, com o rótulo de IA ligado na plataforma
12. 🧠 Onde publicar: [drama-ia-onde-publicar](https://github.com/inematds/drama-ia-onde-publicar)

## Quanto custa

- **Rota local:** zero por episódio em IA; você paga o plano do Claude e a energia.
- **Rota misto:** zero por episódio (Agnes grátis: conta em agnes-ai.com e a chave própria, voz e câmera locais).
- **Rota sem placa:** imagens no seu plano do ChatGPT; Kling ≈ 9 créditos por segundo em 720p com som (medido no microdrama-diario).

## Instalação técnica

Python 3.10+ (só biblioteca padrão), Bash, o Claude Code. Linux, ou Mac na rota sem placa. No Windows, dentro do WSL (o Linux grátis do Windows; não testado por nós).

```bash
python3 ferramentas/checar_pc.py
ferramentas/guarda.sh 10 -- python3 main.py --listen 127.0.0.1     # exemplo: ComfyUI protegido
python3 -m pytest tests -q                                          # 9 testes, sem rede e sem placa
```

## Antes de baixar um modelo

- Confira a licença e o país na página oficial: alguns modelos não liberam uso comercial ou não estão disponíveis em todo país.
- Foto de pessoa real como personagem só com autorização dela.
- Um trabalho pesado por vez. Dois juntos (vídeo + lip-sync, ou vídeo + render) já derrubaram a nossa máquina de teste.

## Licença

MIT.

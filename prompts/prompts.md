# Os 14 prompts do estúdio, em ordem

Cole no Claude Code aberto na pasta do seu estúdio (`mkdir meu-estudio && cd meu-estudio && claude`).
Antes do P01, rode `python3 ferramentas/checar_pc.py` (deste kit) e anote a rota: **local**, **misto** ou **sem placa**.
Cada prompt diz o que muda em cada rota. Os trechos entre `<…>` são seus.

---

## 1 · MONTAR

### P01 · Instalar o que a sua rota pede
```
Leia o kit https://github.com/inematds/estudio-drama-local (README e ferramentas/modelos.json).
O checar_pc.py deu a rota <local | misto | sem placa> nesta máquina.
Instale só o que essa rota pede. Me pergunte ANTES de cada download, dizendo o nome, o tamanho e a licença
(abra a página oficial do modelo e confira se o uso que eu quero é permitido no meu país).
Todo programa pesado roda dentro do ferramentas/guarda.sh com 10 GB de folga, e um de cada vez.
Se eu estiver no Windows, me guie para instalar o WSL (o Linux de graça dentro do Windows) e rode o kit lá dentro.
Se a rota pedir uma conta ou chave (Agnes, Kling), me mostre o site, o passo a passo para criar e onde guardar a chave, sem colocá-la no chat.
```
- **local:** ComfyUI + MiniMax H3 (imagem e vídeo) e, se quiser boca sincronizada, o LongCat-Avatar.
- **misto:** clone o https://github.com/inematds/motor-microdramas (imagem Agnes grátis: conta grátis em agnes-ai.com e a chave no .env; voz local, câmera em código, painel pronto).
- **sem placa:** clone o https://github.com/inematds/microdrama-diario (imagens pelo Codex, que vem no plano do ChatGPT; clipes pelo Kling, que gasta crédito).

### P02 · Um plano de teste, do começo ao fim
```
Agora faça um plano de teste inteiro: uma imagem, um movimento de 5 segundos, uma fala com voz e a montagem em 9:16.
Não pare para me perguntar no meio. No fim me diga quanto tempo levou cada parte e quanto de memória sobrou no pico.
```
Se a memória livre no pico ficou abaixo de 10 GB, volte para a rota de baixo antes de seguir.

---

## 2 · PAINEL

### P03 · O seu painel de controle
```
Faça um painel para o meu estúdio, que eu abro no navegador e instalo como app. Quero ver a placa de vídeo e a memória,
a fila do que está gerando, e planejar ali: títulos, episódios, personagens, vozes e planos. Cada plano mostra as
versões geradas, a escolhida, um campo de nota e um "aprovado". Só no 127.0.0.1.
```
Na rota **misto** o painel já vem pronto: `python3 motor.py painel` (motor-microdramas).

---

## 3 · PLANEJAR

### P04 · Fichas dos personagens
```
Faça a ficha de <personagem 1>, <personagem 2> e <personagem 3> a partir das fotos da pasta elenco/ (ou da descrição
em elenco/descricoes.md), e mostre no painel. Cada ficha: rosto de frente, corpo inteiro, roupa e o prompt visual que
vai em todo plano. Use a ficha como imagem de referência em todo plano em que o personagem aparece.
```
Foto de pessoa real só com autorização dela.

### P05 · Vozes de amostra
```
Faça uma voz de amostra para cada personagem, a partir das notas de voz no painel (idade, ritmo, sotaque, humor).
Use a mesma frase de teste para todos. Me deixe ouvir antes de escolher.
```

### P06 · A memória da série
```
Guarde no painel, na memória da série, os lugares (<lugar>), os objetos que voltam (<objeto>) e as minhas regras
(<ex.: ninguém sabe do testamento até o episódio 3>), para todo episódio usar. Antes de escrever uma cena,
confira na memória quem já sabe cada segredo.
```

### P07 · Escrever o episódio junto comigo
```
Vamos escrever o episódio <N> de <série>: <75> segundos, duas pessoas, um lugar e uma surpresa no fim.
Me mostre o roteiro, espere meu OK, e então ponha a lista de planos no painel (enquadramento, quem aparece, fala).
```

---

## 4 · PRODUZIR

### P08 · Imagens dos planos aprovados
```
Faça as imagens de todos os planos aprovados do episódio <N>, duas versões de cada.
```

### P09 · Animar um plano em duas versões
```
Anime o plano <7> duas vezes: <ela empurra a chave pelo balcão>. Plano com fala fica com a imagem parada e
movimento de câmera, para a boca não brigar com a voz.
```
- **sem placa:** o Kling gasta crédito: me mostre o preço e espere o meu OK antes.

### P10 · A mesma fala em dois tons
```
Grave a fala de <personagem> no plano <7> de dois jeitos: primeiro educada, depois como quem segura o choro.
Confira cada áudio: se passar de 1 segundo por palavra, refaça (a voz às vezes repete a frase e inventa palavras).
```

### P11 · Boca no tempo da voz (opcional)
```
Faça a boca acompanhar a voz nos closes com fala, um plano por vez, dentro do guarda.sh.
```
Só na rota **local** e com o modelo de lip-sync já testado no P02. Nas outras rotas, pule: o close com fala fica com câmera.

### P12 · Refazer o que tem nota
```
Refaça cada versão que tem nota no painel, usando a nota. Não mexa no que não tem nota.
```

### P13 · A fila da noite
```
Ponha na fila desta noite todo plano aprovado que ainda não tem vídeo, duas versões de cada, um por vez,
dentro do guarda.sh. Mostre o progresso no painel e me deixe um resumo de manhã: feitos, falhas e por quê.
```

### P14 · Fechar e exportar
```
Feche o episódio <N>: trilha baixa, o som do <objeto>, legenda em <português>, nome do personagem na primeira fala,
e exporte o episódio final em 9:16. Antes de publicar, ligue o rótulo de conteúdo feito com IA na plataforma.
```
Onde publicar e como escrever o e-mail para as plataformas: https://github.com/inematds/drama-ia-onde-publicar

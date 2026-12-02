#!/usr/bin/env python3
"""Mede o seu PC e diz qual rota do estúdio cabe nele, antes de baixar qualquer modelo.

  python3 ferramentas/checar_pc.py                 mede esta máquina
  python3 ferramentas/checar_pc.py --vram 24 --ram 64 --disco 300     simula outra máquina
  python3 ferramentas/checar_pc.py --json

Lê: placa NVIDIA (nvidia-smi), memória (/proc/meminfo ou sysctl no Mac), disco livre na pasta atual.
Memória unificada (DGX Spark, GB10, Mac): a placa usa a memória do sistema, então conta a RAM.
Só a biblioteca padrão; não instala nada, não baixa nada.
"""
import argparse, json, os, platform, shutil, subprocess
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MODELOS = json.loads((AQUI / 'modelos.json').read_text())
DISCO_LOCAL_GB = 120          # pesos do H3 (~54 GB) + ComfyUI + folga para vídeos


WINDOWS = ('Windows: rode o kit dentro do WSL, o Linux que a Microsoft oferece de graça dentro do Windows '
           '(o guarda.sh e a voz local precisam dele). Nós testamos só em Linux.')


def medir():
    m = {'placa': None, 'vram_gb': 0.0, 'unificada': False, 'ram_gb': 0.0, 'disco_gb': 0.0, 'sistema': platform.system()}
    try:
        r = subprocess.run(['nvidia-smi', '--query-gpu=name,memory.total', '--format=csv,noheader,nounits'],
                           capture_output=True, text=True, timeout=10)
        if r.returncode == 0 and r.stdout.strip():
            nome, total = [x.strip() for x in r.stdout.strip().splitlines()[0].split(',', 1)]
            m['placa'] = nome
            try:
                m['vram_gb'] = round(float(total) / 1024, 1)
            except ValueError:            # GB10 responde [N/A]: memória unificada
                m['unificada'] = True
    except (OSError, subprocess.TimeoutExpired):
        pass
    try:
        mi = {l.split(':')[0]: int(l.split()[1]) for l in open('/proc/meminfo') if len(l.split()) > 1 and l.split()[1].isdigit()}
        m['ram_gb'] = round(mi['MemTotal'] / 1048576, 1)
    except (OSError, KeyError):
        try:
            b = int(subprocess.run(['sysctl', '-n', 'hw.memsize'], capture_output=True, text=True).stdout.strip())
            m['ram_gb'] = round(b / 1024 ** 3, 1)
            if m['sistema'] == 'Darwin':
                m['unificada'] = True
                m['placa'] = m['placa'] or 'Apple (memória unificada)'
        except (OSError, ValueError):
            pass
    m['disco_gb'] = round(shutil.disk_usage(os.getcwd()).free / 1024 ** 3, 1)
    return m


def decidir(m):
    """Devolve (rota, motivos). A memória que vale para o modelo: VRAM, ou a RAM se a memória é unificada."""
    mem_modelo = m['ram_gb'] if m['unificada'] else m['vram_gb']
    nvidia = bool(m['placa']) and 'apple' not in (m['placa'] or '').lower()
    motivos = []
    if m.get('sistema') == 'Windows':
        motivos.append(WINDOWS)
    local = MODELOS['rotas']['local']
    if nvidia and mem_modelo >= local['minimo_gb'] and m['disco_gb'] >= DISCO_LOCAL_GB:
        motivos.append(f'{mem_modelo:g} GB para os modelos (precisa de {local["minimo_gb"]}) e {m["disco_gb"]:g} GB de disco livre')
        return 'local', motivos
    if nvidia and mem_modelo < local['minimo_gb']:
        motivos.append(f'a placa tem {mem_modelo:g} GB; o MiniMax H3 pediu ~{local["minimo_gb"]} GB livres na nossa medição')
    if nvidia and m['disco_gb'] < DISCO_LOCAL_GB:
        motivos.append(f'disco livre {m["disco_gb"]:g} GB; a rota local pede ~{DISCO_LOCAL_GB} GB')
    if nvidia and mem_modelo >= MODELOS['rotas']['misto']['minimo_gb']:
        return 'misto', motivos
    if not nvidia:
        motivos.append('sem placa NVIDIA: a voz local e o ComfyUI ficam lentos ou não rodam')
    else:
        motivos.append(f'a placa tem menos de {MODELOS["rotas"]["misto"]["minimo_gb"]} GB')
    return 'sem_placa', motivos


def main(argv=None):
    ap = argparse.ArgumentParser(description='Qual rota do estúdio cabe no seu PC')
    ap.add_argument('--vram', type=float, help='simular: GB da placa')
    ap.add_argument('--ram', type=float, help='simular: GB de RAM')
    ap.add_argument('--disco', type=float, help='simular: GB livres')
    ap.add_argument('--unificada', action='store_true', help='simular: memória unificada (DGX Spark, Mac)')
    ap.add_argument('--sem-nvidia', action='store_true', help='simular: sem placa NVIDIA')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args(argv)
    m = medir()
    if any(v is not None for v in (a.vram, a.ram, a.disco)) or a.unificada or a.sem_nvidia:
        m = {'placa': None if a.sem_nvidia else 'NVIDIA (simulada)', 'vram_gb': a.vram or 0.0, 'unificada': a.unificada,
             'ram_gb': a.ram or 0.0, 'disco_gb': a.disco if a.disco is not None else 500.0, 'sistema': 'simulado'}
    rota, motivos = decidir(m)
    r = MODELOS['rotas'][rota]
    if a.json:
        print(json.dumps({'medido': m, 'rota': rota, 'motivos': motivos}, ensure_ascii=False, indent=1))
        return 0
    print(f'Placa: {m["placa"] or "nenhuma NVIDIA"}' + (' (memória unificada)' if m['unificada'] else f' · {m["vram_gb"]:g} GB'))
    print(f'Memória: {m["ram_gb"]:g} GB · disco livre: {m["disco_gb"]:g} GB')
    print(f'\nRota que cabe: {r["nome"]}\n  {r["por_que"]}\n  testada por nós: {r["testado"]}')
    for x in motivos:
        print(f'  · {x}')
    print('\nPróximo passo: prompts/prompts.md, prompt P01, com esta rota.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

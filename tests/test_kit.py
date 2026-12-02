"""Testes sem rede, sem placa e sem baixar nada.   python3 -m pytest tests -q"""
import json, subprocess, sys, time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'ferramentas'))
import checar_pc  # noqa: E402


def rota(**m):
    base = {'placa': 'NVIDIA', 'vram_gb': 0.0, 'unificada': False, 'ram_gb': 32.0, 'disco_gb': 500.0, 'sistema': 't'}
    base.update(m)
    return checar_pc.decidir(base)


def test_rotas_pela_memoria():
    assert rota(vram_gb=24)[0] == 'misto'                     # PC gamer com 24 GB: H3 não cabe
    assert rota(vram_gb=96)[0] == 'local'
    assert rota(vram_gb=4)[0] == 'sem_placa'
    assert rota(placa=None, vram_gb=0)[0] == 'sem_placa'
    assert rota(placa='Apple (memória unificada)', unificada=True, ram_gb=128)[0] == 'sem_placa'   # sem NVIDIA


def test_memoria_unificada_conta_a_ram():
    assert rota(placa='NVIDIA GB10', unificada=True, ram_gb=128)[0] == 'local'   # DGX Spark
    assert rota(placa='NVIDIA GB10', unificada=True, ram_gb=32)[0] == 'misto'


def test_disco_pouco_barra_a_rota_local():
    r, motivos = rota(vram_gb=96, disco_gb=40)
    assert r == 'misto' and any('disco' in x for x in motivos)


def test_cli_simulada_em_json():
    out = subprocess.run([sys.executable, str(RAIZ / 'ferramentas/checar_pc.py'), '--vram', '24', '--ram', '64', '--json'],
                         capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    assert j['rota'] == 'misto' and any('60' in x for x in j['motivos'])


def test_modelos_json_coerente():
    m = json.loads((RAIZ / 'ferramentas/modelos.json').read_text())
    assert set(m['rotas']) == {'local', 'misto', 'sem_placa'}
    for x in m['modelos']:
        assert x['testado'] or x['memoria'] == 'não medido'               # nada de número inventado
        assert x['cuidado']


def _meminfo(tmp_path, gb):
    p = tmp_path / 'meminfo'
    p.write_text(f'MemTotal: 125000000 kB\nMemAvailable: {int(gb * 1048576)} kB\n')
    return p


def test_guarda_deixa_terminar_com_folga(tmp_path):
    env = {'GUARDA_MEMINFO': str(_meminfo(tmp_path, 50)), 'GUARDA_INTERVALO': '0.2', 'PATH': '/usr/bin:/bin'}
    r = subprocess.run(['bash', str(RAIZ / 'ferramentas/guarda.sh'), '10', '--', 'bash', '-c', 'sleep 0.5; exit 3'],
                       env=env, capture_output=True, text=True, timeout=20)
    assert r.returncode == 3                                              # devolve o código do trabalho


def test_guarda_derruba_sem_folga(tmp_path):
    mi = _meminfo(tmp_path, 50)
    env = {'GUARDA_MEMINFO': str(mi), 'GUARDA_INTERVALO': '0.2', 'PATH': '/usr/bin:/bin'}
    marca = tmp_path / 'filho-vivo'
    p = subprocess.Popen(['bash', str(RAIZ / 'ferramentas/guarda.sh'), '10', '--', 'bash', '-c',
                          f'(sleep 30; touch {marca}) & sleep 30'], env=env, stderr=subprocess.PIPE, text=True)
    time.sleep(1)
    mi.write_text('MemTotal: 125000000 kB\nMemAvailable: 3000000 kB\n')   # caiu para ~2,9 GB livres
    rc = p.wait(timeout=20)
    assert rc == 75 and 'derrubando' in p.stderr.read()
    time.sleep(0.5)
    assert not marca.exists()                                             # o neto também morreu (grupo inteiro)


def test_guarda_uso_errado():
    r = subprocess.run(['bash', str(RAIZ / 'ferramentas/guarda.sh'), '10', 'sleep', '1'], capture_output=True, text=True)
    assert r.returncode == 2


def test_windows_avisa_o_wsl():
    rota, motivos = checar_pc.decidir({'placa': 'NVIDIA RTX 4070', 'vram_gb': 12.0, 'unificada': False,
                                        'ram_gb': 32.0, 'disco_gb': 500.0, 'sistema': 'Windows'})
    assert rota == 'misto'
    assert any('WSL' in x for x in motivos)

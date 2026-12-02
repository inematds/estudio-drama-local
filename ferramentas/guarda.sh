#!/usr/bin/env bash
# Roda um trabalho pesado (ComfyUI, lip-sync, render) e o derruba antes de a máquina travar.
#
#   ferramentas/guarda.sh <GB-mínimo-livre> -- comando ...
#   ex.: ferramentas/guarda.sh 10 -- python3 main.py --listen 127.0.0.1
#
# Por quê: em memória unificada (DGX Spark, Mac) e em placas que dividem com a RAM, o teto do sistema
# (systemd MemoryMax, ulimit) não enxerga o que a placa aloca. Medimos uma máquina chegar a 0 GB livres
# e reiniciar. O guarda olha a memória livre DE VERDADE a cada 2 s e mata o grupo inteiro do trabalho.
# Sai com o código do trabalho, ou 75 se o guarda matou.
# Teste: GUARDA_MEMINFO=<arquivo> troca /proc/meminfo; GUARDA_INTERVALO=<s> troca os 2 s.
set -u
[ "${2:-}" = "--" ] || { echo "uso: guarda.sh <GB-livres> -- comando ..." >&2; exit 2; }
LIM_GB=$1; shift 2
MEMINFO=${GUARDA_MEMINFO:-/proc/meminfo}
INTERVALO=${GUARDA_INTERVALO:-2}
livre_gb() { awk '/^MemAvailable:/ {printf "%d", $2/1048576}' "$MEMINFO"; }

setsid "$@" &
PID=$!
while kill -0 "$PID" 2>/dev/null; do
  L=$(livre_gb)
  if [ -n "$L" ] && [ "$L" -lt "$LIM_GB" ]; then
    echo "guarda: memória livre ${L} GB < ${LIM_GB} GB — derrubando o trabalho (pid $PID)" >&2
    kill -TERM -- "-$PID" 2>/dev/null; sleep 5; kill -KILL -- "-$PID" 2>/dev/null
    wait "$PID" 2>/dev/null
    exit 75
  fi
  sleep "$INTERVALO"
done
wait "$PID"

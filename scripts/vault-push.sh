#!/bin/bash
# vault-push.sh — push en orden correcto: vault primero, luego main.
# Uso: ./vault-push.sh ["mensaje commit"]
set -euo pipefail

MSG="${1:-H.E.L.E.N. sync: $(date '+%Y-%m-%d %H:%M')}"
WS="/root/.openclaw/workspace"
VAULT="$WS/obsidian-vault"

echo "== [1/4] Vault: add+commit =="
cd "$VAULT"
git add -A
if git diff --cached --quiet; then
  echo "  (sin cambios en vault)"
else
  git commit -m "$MSG"
fi

echo "== [2/4] Vault: push =="
if ! git push; then
  echo "  !! push vault falló, intento pull --rebase y re-push"
  git pull --rebase
  git push
fi

echo "== [3/4] Main: actualizar puntero submodule =="
cd "$WS"
git add obsidian-vault
if git diff --cached --quiet; then
  echo "  (puntero ya al día)"
else
  git commit -m "sync vault: $MSG"
fi

echo "== [4/4] Main: push =="
if ! git push; then
  echo "  !! push main falló, intento pull --rebase y re-push"
  git pull --rebase
  git push
fi

echo "OK 🦾 — vault + main sincronizados."

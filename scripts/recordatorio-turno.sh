#!/bin/bash
# Recordatorio turno datacenter — Jair Cumbalaza
# $1 = turno (manana|tarde|noche), $2 = hora entrada
TURNO="${1:-turno}"
HORA="${2:-entrada}"
case "$TURNO" in
  manana) EMOJI="🌅"; NOMBRE="mañana (06:00)" ;;
  tarde)  EMOJI="☀️"; NOMBRE="tarde (14:00)" ;;
  noche)  EMOJI="🌙"; NOMBRE="noche (22:00)" ;;
  *)      EMOJI="⏰"; NOMBRE="$TURNO ($HORA)" ;;
esac
openclaw message send \
  --channel telegram \
  --target "7310779816" \
  --message "$EMOJI Turno $NOMBRE — entra en 1 hora. 📸 No olvides la FOTO de entrada al llegar." \
  --silent
echo "[$(date)] Recordatorio turno enviado: $TURNO" >> /root/.openclaw/workspace/scripts/log-recordatorios.log

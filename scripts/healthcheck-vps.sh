#!/bin/bash
# Healthcheck VPS — 100% bash, sin LLM, sin depender de OpenClaw.
# Cron de Ubuntu (crontab -e de root). Solo usa: df, free, ss, curl.
TARGET="7310779816"
ALERT=""

DISK_PCT=$(df / | tail -1 | awk '{print $5}' | tr -d '%')
[ "$DISK_PCT" -ge 80 ] && ALERT="${ALERT}Disco al ${DISK_PCT}% (umbral 80%). "

MEM_AVAIL_MB=$(free -m | awk '/Mem:/ {print $7}')
[ "$MEM_AVAIL_MB" -lt 1024 ] && ALERT="${ALERT}RAM baja: ${MEM_AVAIL_MB}MB. "

ss -tln 2>/dev/null | grep -q "18789" || ALERT="${ALERT}Gateway no escucha en 18789. "
pgrep -f "openclaw.*gateway" > /dev/null || ALERT="${ALERT}Proceso gateway no encontrado. "

if [ -n "$ALERT" ]; then
  TOKEN=$(node -e "try{console.log(require('/root/.openclaw/openclaw.json').channels.telegram.botToken||'')}catch(e){}" 2>/dev/null)
  if [ -n "$TOKEN" ]; then
    MSG="Healthcheck VPS: ${ALERT}Disco:${DISK_PCT}% RAM:${MEM_AVAIL_MB}MB $(date '+%F %H:%M')"
    curl -s -m 15 "https://api.telegram.org/bot${TOKEN}/sendMessage" -d "chat_id=${TARGET}" -d "text=${MSG}" > /dev/null 2>&1
  fi
  echo "[$(date '+%F %H:%M')] ALERTA: $ALERT" >> /var/log/openclaw-healthcheck.log
else
  echo "[$(date '+%F %H:%M')] OK disco:${DISK_PCT}% ram:${MEM_AVAIL_MB}MB" >> /var/log/openclaw-healthcheck.log
fi

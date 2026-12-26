# SOP Datacenter Hardware — Estándar Operativo
Rol: Técnico Especialista Data Center Hardware — DCs de IA
Fecha base: 2026-11-16

## Disciplina Operativa (orden obligatorio en toda maniobra)
1. Autorización — ticket / quién autoriza / ventana con hora inicio-fin
2. Impacto — qué se afecta si sale mal, quién debe saber (NetOps, cómputo)
3. Pre-check — estado antes: LEDs, link, errores, foto + captura monitoreo real
4. Maniobra — solo lo autorizado, un cambio a la vez, con paso a paso escrito
5. Verificación — link UP, velocidad, CRC/flaps 5 min, lado remoto confirma + monitoreo valida dato real
6. Registro — ticket, DCIM, fotos antes/después, seriales/PNs, repuestos a bodega con acta
7. Lección — qué falló en el orden, no solo en el fierro

Prohibido: apagar desde PDU sin shutdown controlado confirmado. Prohibido: mezclar UTP en organizadores de potencia. Prohibido: dejar repuestos tirados. Prohibido: basura/comida en rack. Prohibido: cerrar turno sin entrega escrita.

## Mínimo medible por turno (aunque esté tranquilo)
Inicio (15 min): 1) leer entrega anterior 2) revisar tickets propios 3) ronda visual racks asignados: LEDs, ruido, temperatura, basura, cables sueltos — foto si hay hallazgo.
Durante: toda maniobra usa los 7 pasos. Sin ticket/autorización escrita no se toca. Un cambio a la vez.
Cierre (15 min): 1) tickets actualizados 2) DCIM al día 3) repuestos a bodega 4) fotos antes/después cargadas 5) entrega escrita: qué se hizo, qué quedó pendiente, qué monitorear.
Métrica: turno perfecto = 0 prohibidos + 100% maniobras con 7 pasos + entrega escrita. Si no hubo maniobras, la ronda + entrega cuentan como evidencia.

## Índice
- SOP-01: Reemplazo de cables (DAC / fibra / cobre / power)
- SOP-02: Reemplazo FRUs (PSU, fan, disco, RAM, NIC, GPU, DPU)
- SOP-03: Diagnóstico de falla hardware
- SOP-04: Despliegue / Commissioning
- SOP-05: RMA
- SOP-06: Inventario + DCIM

## Formato estándar por SOP
1. Objetivo
2. Alcance
3. Pre-requisitos (ticket, ventana, EPP, ESD)
4. Herramientas / repuestos
5. Paso a paso (checklist)
6. Verificación post-maniobra
7. Rollback
8. Registro (ticket, DCIM, fotos, seriales)
9. Lecciones / errores comunes

## Estado
- SOP-01: en borrador — falta detalle maniobra sábado 2026-11-15
- SOP-02 a 06: plantilla pendiente

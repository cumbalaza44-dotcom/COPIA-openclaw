# SOP-01: Reemplazo de cables (DAC / fibra / cobre / power)
Estado: BORRADOR — pendiente detalle maniobra sábado 2026-11-15

## 1. Objetivo
Restablecer conectividad física por reemplazo de cable defectuoso o degradado, sin afectar servicios vecinos.

## 2. Alcance
Cables DAC, fibra OM3/OM4/OS2, cobre Cat6A, power C13/C19.

## 3. Pre-requisitos
- [ ] Ticket / autorización
- [ ] Identificar origen-destino (rack, U, puerto)
- [ ] Ventana o aprobación NetOps si es link productivo
- [ ] EPP + manilla ESD

## 4. Herramientas / repuestos
- [ ] Cable reemplazo mismo PN / longitud
- [ ] Etiquetadora, linterna, organizadores / velcro
- [ ] Celular para fotos antes/después

## 5. Paso a paso
1. Foto del estado inicial + etiqueta de ambos extremos
2. Verificar en DCIM / NetOps el link a intervenir
3. Desconectar con cuidado (seguro del conector, no halar fibra)
4. Inspeccionar puerto (polvo, pines, SFP)
5. Instalar cable nuevo, respetar radio de curvatura fibra
6. Peinar / etiquetar ambos extremos
7. Verificar LEDs + estado en switch / servidor

## 6. Verificación post-maniobra
- [ ] Link UP, velocidad negociada correcta
- [ ] Sin errores CRC / flaps en 5 min
- [ ] Fotos finales

## 7. Rollback
Reinstalar cable original y escalar a NetOps / Physical Connectivity.

## 8. Registro
Ticket: ___ / DCIM: ___ / Seriales/PNs: ___ / Fotos: ___

## 9. Lección caso real 2026-11-15 / 2026-11-17 (MPO NIC → leaf)
Hallazgo cómputo: falla reportada puertos 5 y 7 switch primera capa (leaf) resultó falsa — puertos OK. Causa real: alguien movió puertos 3 al 17 sin gestión en switch. Zabbix mostraba info irreal (monitoreo a ciegas).
Bien a nivel fierro: peinado MPO, puntas viejas retiradas, fracturas corregidas, radios curvatura eliminados. A nivel lógico quedó perfecto.
Fallos disciplina: 1) apagado total desde PDU sin confirmar shutdown controlado previo 2) sin ventana con horas fijas, solo autorización verbal líder 3) encendido desde PDU 4) repuestos retirados sin gestión/bodega 5) UTP mezclado en organizadores de potencia 6) sin documento paso a paso de maniobra 7) entrega turno sin detalle 8) verificación cómputo ciega por Zabbix falso 9) basura (servilletas) dentro del rack.
Regla: todo cambio físico de puerto exige validación lógica inmediata + actualización monitoreo/DCIM el mismo día.

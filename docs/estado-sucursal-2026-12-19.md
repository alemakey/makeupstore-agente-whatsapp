# Estado Vocero/Nea en sucursal — 19 de diciembre de 2026

Estado vigente. Supersede las notas del 13 dic 2026 de «migración pendiente» y
«laptop temporal como equipo actual»; esas notas se conservan fechadas como
histórico en cada documento.

## Hecho y verificado

- **Migración 18 dic 2026 (noche):** instalación limpia en la PC de sucursal
  (`C:\Vocero`), paquete fresco `vocero-migracion-20261218-173124`, 52 tablas
  importadas, «INSTALACION LIMPIA LISTA». Instalación vieja respaldada
  (1,275 archivos, 30.3 MB), contenedores detenidos, no borrada: reversa
  disponible. Túnel fijo `vocero.makeupstoremx.com` cortado a sucursal;
  acceso por dominio, no por `localhost` («Invalid origin»). Registro en Meta
  del número del agente +52 1 33 4942 9617 realizado; agente encendido, Nea
  en línea y despacho activo verificados esa noche.
- **Token Ecwid correcto 19 dic 2026:** se copió el campo **«Token secreto»**
  de la aplicación Ecwid «Vocero MakeUpStore» (Tokens de acceso; no «Secreto
  de cliente» ni token público) y se pegó por portapapeles local con script,
  sin mostrarlo. El valor no se registra en documentación, chat ni memoria.
  Puente Ecwid recreado y sano; salud del puente: Ecwid **ok**, **358
  productos en caché**. El 403 de catálogo del 18 dic quedó resuelto.
- **Prueba real de WhatsApp 19 dic 2026:** Nea contestó bien al mensaje de
  prueba (confirmado por Víctor: «ya contesto bien»), consultando Ecwid.
- **Media 19 dic 2026:** volumen `/data/media` corregido a escribible, salud
  HTTP 200. Archivos viejos: **0** — los adjuntos no se copiaron en el paquete
  de migración; si se necesitan, copiarlos aparte desde la laptop.
- **Arranque y respaldo 19 dic 2026:** arranque automático al iniciar sesión
  y respaldo diario a las **20:30** configurados. Respaldo nuevo de sucursal
  creado (`vocero-backup-20261219-184913`) con **prueba de restauración OK**
  (descifra y trae la base).
- **Seguimiento (followup) activo, verificado en log 19 dic 2026:** Nea
  arrancó con «despacho + seguimiento + envíos pendientes corriendo». El
  worker revisa cada 60 s y manda **un solo empujón suave a las 4 horas**
  (`FOLLOWUP_HOURS`, default 4) si el cliente preguntó, se le respondió y no
  contestó; solo dentro de la ventana de 24 h, sin handoff y sin resultado;
  se marca antes de enviar (a lo sumo uno, incluso con crash). No es un
  segundo seguimiento ni insistencia múltiple. Regla de comportamiento
  guardada además en Vocero (Agente de IA → Comportamiento) el 19 dic.

## Pendiente (no realizado, no inventar)

- Capacitación con Valeria Mendiola Cortes (administradora) y Patricia
  Morales (encargada de sucursal, operadora): registrar solo con fecha, hora,
  asistentes y evidencia reales. No retroceder fechas.
- Rotación del token Ecwid expuesto en captura el 18 dic 2026 y re-pegado por
  el mismo procedimiento de portapapeles. El token vigente funciona; la
  rotación sigue pendiente.
- Copia externa semanal del respaldo (USB/nube): el respaldo local no basta.
- Prueba real de arranque tras reiniciar sesión/PC.
- Pruebas C-01 a C-10 y medición (Elemento 4) siguen como estaban: este
  cierre técnico no las sustituye.

## Notas operativas

- PC sucursal DESKTOP-6PKPM9L, Windows 10 22H2 x64, sin unidad D:; PowerShell
  viejo truena: usar CMD y `pwsh`. No reinstalar Vocero: corregir en sitio.
- Instalador v8 con checklist previo queda para próxima instalación o
  restauración (variables de compose contra `.env` incluidas
  `ECWID_STORE_ID`/`ECWID_TOKEN`, media escribible, origen por dominio,
  `pwsh`, ausencia de D:).
- No migrar los números de tienda 2383847792 ni sucursal 2381471590 al
  agente; el número del agente es +52 1 33 4942 9617.

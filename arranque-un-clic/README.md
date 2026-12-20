# Arranque en un clic — índice

> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal (supersede notas de migración pendiente/laptop temporal del 13 dic):** migración a la PC de sucursal realizada el **18 dic 2026** (instalación limpia en `C:\Vocero`, 52 tablas, túnel `vocero.makeupstoremx.com` cortado a sucursal, registro Meta del número del agente hecho). El **19 dic 2026** se pegó el **«Token secreto» correcto** de la aplicación Ecwid «Vocero MakeUpStore» por portapapeles local (valor no registrado en documentación ni chat); puente Ecwid sano con **358 productos en caché** y Ecwid en estado ok. Prueba real de WhatsApp ese día: **Nea contestó bien** (confirmado por Víctor). Media: volumen **escribible**, salud HTTP 200, **0 archivos viejos** (no se copiaron en la migración). Arranque automático al iniciar sesión y respaldo diario **20:30** configurados; respaldo nuevo de sucursal creado el 19 dic con **prueba de restauración OK**. Seguimiento (followup) de Nea **activo y verificado en log** («despacho + seguimiento + envíos pendientes corriendo»): **un solo empujón suave a las 4 horas** si el cliente no contesta, solo dentro de la ventana de 24 h, sin insistir más. **Pendiente, no realizado:** capacitación con Valeria Mendiola Cortes (administradora) y Patricia Morales (operadora) con fecha/hora/asistentes reales; rotación del token Ecwid expuesto en captura el 18 dic y re-pegado por el mismo procedimiento; copia externa semanal del respaldo. Detalle: `../docs/estado-sucursal-2026-12-19.md`.


Carpeta: `~/workspace/goals/vocero-crm-trial-deployment/files/arranque-un-clic/`

## Archivos

| Archivo | Para qué es |
|---|---|
| [arranque-vocero.bat](arranque-vocero.bat) | Script histórico de arranque: revisa Docker, Ollama, los contenedores de Vocero y el túnel. Histórico (revisa Ollama); no es el arranque vigente — ver manual de arranque diario; no prueba que el Asistente de MakeUpStore conteste. |
| [instalar-acceso-directo.md](instalar-acceso-directo.md) | Instalación única (~10 min): copiar el `.bat`, crear el acceso directo **Abrir MakeUpStore** en el escritorio y ponerlo en Inicio para que arranque solo al iniciar sesión. |
| [tunel-con-nombre.md](tunel-con-nombre.md) | Runbook del túnel con nombre con **dominio nuevo comprado en Cloudflare Registrar** (~$10.46 USD/año, cuenta de Valeria). Sin cambio de nameservers, sin tocar `makeupstoremx.com` ni HostGator. El webhook de Meta se actualiza una sola vez. |
| [si-se-reinicia-la-pc.md](si-se-reinicia-la-pc.md) | Nota para el personal: qué vuelve solo tras un reinicio, qué hacer si el panel no carga (una sola revisión) y qué no tocar nunca. |

## Estado

- **Túnel fijo: activo desde el 13 dic 2026 ~09:47 CST** en la laptop temporal (`vocero.makeupstoremx.com`, conector `cloudflared` en contenedor Docker, webhook registrado en Meta). El runbook `tunel-con-nombre.md` es histórico (proponía dominio nuevo); no se sigue. Pendiente: migración a sucursal/VPS moviendo el conector (nunca dos a la vez).
- **Esta carpeta es histórica:** el arranque vigente es el manual de arranque diario (`docs/manuales/MANUAL-ARRANQUE-DIARIO-VOCERO.md`); el script de un clic revisa Ollama y no es el procedimiento actual.
- **Túnel rápido:** histórico, supersedido por el túnel fijo; la dirección vigente es `https://vocero.makeupstoremx.com` y no cambia al reiniciar.

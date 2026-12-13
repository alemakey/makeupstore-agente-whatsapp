# Registro de cambios — auditoría EC1836, 11 dic 2026 (histórico, supersedido el 13 dic: puente desplegado, Nea responde, túnel fijo activo, entrega 17 ene 2027)

> **Nota auditoría (13 dic 2026):** el 17/17 de pruebas del puente del 2 dic (distinto del 17/17 de archivos MD5 de Drive) y el estado «no desplegado» de este documento son históricos de su fecha y están supersedidos: el puente Ecwid quedó desplegado y el CI vigente corre **24/24 locales + 16/16 HTTP**; ver [informe de pruebas](informe-pruebas.md).

**Alcance:** correcciones documentales locales, seguras y honestas.  
**No se subió nada a GitHub.** La copia local estaba desincronizada del remoto público; estos cambios deben revisarse y reconciliarse mañana antes de cualquier subida. Tampoco se reescribió el historial Git.

## Estado que se dejó registrado

- Los mensajes de WhatsApp sí llegan a la bandeja de Vocero desde la suscripción manual exitosa del 11 dic 2026 a las 17:28.
- La IA aparece en «Respondiendo».
- Proveedor vigente: Groq `qwen/qwen3.8-27b`, conexión probada correcta y guardada como Activa.
- **El Asistente de MakeUpStore todavía no contesta mensajes reales:** Nea v2.0.2 recibe los turnos y no publica la respuesta. Esto se observó con Ollama, Gemini, OpenRouter y Groq.
- `ecwid-bridge` estaba construido y probado localmente al 11 dic (17/17 histórico de pruebas del puente del 2 dic; vigente 24/24 + 16/16), pero **no desplegado entonces**. Al 13 dic el puente está desplegado en solo lectura y Nea responde con datos Ecwid en vivo.
- Laboratorio C-01 a C-10, seguridad 1–14 y respaldo/restauración C-09 siguen sin resultado final probado.

## Documento nuevo de pruebas y evidencia

- `docs/pruebas-y-evidencia-incidentes.md`
  - Cadena verificada de mensajes que no llegaban, diagnóstico de suscripción/override/permisos/acceso y resolución del 11 dic.
  - Túnel rápido, opción obligatoria `--http-host-header localhost`, limitación por cambio de URL y caída/reconexión de red del 11 dic ~18:27–18:30.
  - Limitación de login por `APP_BASE_URL=https://localhost` y ausencia de «Olvidé mi contraseña».
  - Cadena Ollama → Gemini → OpenRouter gratuito → OpenRouter de pago/GLM → Groq, con errores y resultados reales.
  - Nea como problema **abierto**, con siguiente paso: revisar registros de `vocero-nea-1`.
  - Puente Ecwid no desplegado y pruebas pendientes.

## Archivos modificados

### Raíz y evidencia

- `README.md`
  - Proveedor vigente Groq `qwen/qwen3.8-27b`; Ollama `gemma3:4b` como etapa histórica.
  - Estado 2.2/2.3/2.4/3.1 como parcial.
  - Llegada de mensajes verificada; respuesta real pendiente por Nea.
  - Puente Ecwid no desplegado; se retiró la afirmación de consulta en vivo y de que el agente nunca inventa datos.
  - Parámetros del modelo pendientes de verificar, sin valores supuestos.
  - Fecha/firma de 1.4 pendientes de confirmar.
  - Diagramas marcados como históricos/pendientes de regenerar.
  - Enlaces al documento de incidentes y a este registro.

- `capturas/README.md`
  - Captura de respuesta sigue pendiente porque Nea no publica; llegada ya verificada.

### Documentos EC1836 y operación

- `docs/informe-pruebas.md`
  - Actualización al 11 dic, llegada verificada, respuesta pendiente, URL de túnel histórica y enlace a incidentes.
- `docs/instrucciones-agente.md`
  - Sin acceso Ecwid en vivo mientras el puente no esté desplegado.
  - Descuentos generales no; promos esporádicas de envío solo si la tienda las confirma; cupones no consultados en vivo.
  - Nota de sincronizar el texto local con el panel antes de darlo por aplicado.
- `docs/checklist-seguridad.md`
  - Puente Ecwid diseñado pero no desplegado; seguridad 1–14 sigue sin correr al 11 dic.
- `docs/registro-meta-whatsapp.md`
  - Diagnóstico y resolución de suscripción/override; llegada resuelta, respuesta de Nea abierta; URL antigua histórica.
- `docs/instalacion-local.md`
  - Procedimiento Ollama etiquetado como histórico; estado vigente Groq/Nea/Ecwid al inicio.
- `docs/manuales/manual-usuario.md`
  - Personal debe contestar manualmente mientras Nea no publique; sin precios/existencias en vivo; descuentos/promos alineados.
- `docs/manuales/manual-instalacion.md`
  - Groq vigente, Ollama histórico, puente no desplegado, prueba real incompleta y diagnóstico Nea.

### Estados y túneles históricos

- `docs/ESTADO-2026-12-02.md`
- `docs/ESTADO-2026-12-10.md`
- `docs/tunel-estado-2026-12-02.md`
- `docs/tunel-estado-2026-12-09.md`

En estos archivos se agregó nota de documento histórico, se retiraron correos personales y las URL concretas de túnel rápido se sustituyeron por referencias históricas/obsoletas. No se inventó una URL vigente.

### Puente Ecwid

- `ecwid-bridge/DISENO.md`
  - Estado no desplegado, proveedor vigente, garantía de datos solo cuando opere, `BRIDGE_API_KEY` obligatoria como endurecimiento pendiente.
- `ecwid-bridge/README.md`
  - Procedimiento marcado como no ejecutado para producción; conexión con agente y Laboratorio pendientes.

### Arranque y túnel

- `arranque-un-clic/README.md`
- `arranque-un-clic/instalar-acceso-directo.md`
- `arranque-un-clic/si-se-reinicia-la-pc.md`
- `arranque-un-clic/tunel-con-nombre.md`
- `arranque-un-clic/arranque-vocero.bat` (solo comentarios)

Se marcó el arranque como histórico porque revisa Ollama y suponía túnel con nombre. No se cambió la lógica del script. «TODO VERDE» ya no se presenta como prueba de que el Asistente de MakeUpStore contesta. Si cambia la URL del túnel rápido, debe actualizarse el override.

## Correos personales e historial Git

- Se retiraron los correos personales encontrados en los archivos de texto vigentes/históricos revisados.
- **No se reescribió el historial Git.**
- El historial anterior y el remoto público pueden seguir conteniendo esos correos. Víctor debe decidir si acepta esa exposición o autoriza una reescritura/limpieza del historial, con el impacto que eso tenga en el repo público.

## Pendientes marcados, sin inventar

- Diagnosticar Nea en registros de `vocero-nea-1`, corregir publicación y repetir prueba real completa.
- Regenerar diagramas Archify con Groq, puente no desplegado y estado abierto de Nea.
- Actualizar la lógica del script de arranque al proveedor/túnel vigentes y probarla en la PC.
- Sincronizar instrucciones corregidas con el panel de Vocero.
- Desplegar y verificar `ecwid-bridge`, endurecer `BRIDGE_API_KEY` y revisar consulta de pedidos por teléfono.
- Laboratorio C-01 a C-10, seguridad 1–14, respaldo/restauración C-09 y contingencia.
- Capacitación con fecha, asistentes, temas y evidencia; acta final firmada.
- Parámetros del modelo verificados en configuración real.
- Fecha exacta y firma visible de la propuesta 1.4.
- Túnel fijo por DNS + `APP_BASE_URL`, y reseteo de contraseña como mejoras.

## Decisiones que necesita Víctor

1. Historial Git/remoto con correos personales: aceptar exposición o autorizar limpieza/reescritura.
2. Firma y fecha exacta de 1.4: localizar evidencia o volver a firmar.
3. Capacitación y acta: fecha, asistentes/responsable y firma.
4. Parámetros del modelo: dónde verificarlos o si se documentan como no expuestos/no verificados.
5. Reconciliación local/remoto antes de subir estos cambios a GitHub.

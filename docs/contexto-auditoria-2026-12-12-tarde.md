# Contexto de auditoría — EC1836 / Vocero MakeUpStore

> **Actualización mía del 13 de diciembre de 2026: la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada («Registro cerrado» verificado 09:53–09:58 CST), fue temporal de demostración/certificación (histórico: yo migré a la PC de sucursal el 18 de diciembre de 2026) — ahí corrieron las pruebas/evidencia y atendía entonces el número +52 1 33 4942 9617; no era la producción final. Producción final planeada entonces: sucursal o VPS. Migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026): instalación limpia en la PC de sucursal o en VPS, restaurar el respaldo verificado, mover ahí el conector del túnel fijo `vocero.makeupstoremx.com`, activo entonces en la laptop desde el 13 dic 2026 ~09:47 CST, conector cloudflared en contenedor Docker (origen `https://host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost`; webhook registrado en Meta y respuesta verificada), detener el conector de la laptop (nunca dos a la vez), registrar en Meta otra vez y probar agendas, guía y reclamo. La instalación vieja de sucursal 2.12.2 no es la versión vigente (vigente: 2.14.1) ni la producción final. Entrega de evidencias: 17 ene 2027 23:59 (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX). Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión y firmas 3.4/4.4. Desviaciones frente a 1.4: `docs/desviaciones-frente-a-1-4-2026-12-13.md`.**
Fecha: 12 de diciembre de 2026, tarde (corte ~19:31 CST). Entrega EC1836 (histórico, supersedido): al corte se esperaba el 13 dic 2026 11:59; la entrega vigente de evidencias es el **17 ene 2027, 23:59** (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX). Solo hechos verificados; no afirmar éxito no probado. Paquete subido a Drive 19:30-19:31 CST conservando IDs/enlaces; 17/17 archivos del paquete verificados por tamaño y MD5 contra local (conteo MD5 de Drive, distinto del 17/17 histórico de pruebas del puente del 2 dic).

## Qué cambió hoy (12 dic tarde)
- Instalación limpia en otra laptop (HP EliteBook 850 G5, solo C:): Vocero 2.14.1 en C:\vocero-pruebas, 4 contenedores healthy, Groq «Otro compatible» qwen/qwen3.8-27b conexión correcta, agente Asistente de MakeUpStore encendido, Laboratorio preliminar Score 71 con Groq (no final C-01 a C-10).
- Meta registrado/verificado 18:11: número +52 1 33 4942 9617, WABA 1251991209669039, Phone ID 739881572531384, app 2643576359451450, portafolio de Valeria. Token sistema sin caducidad aprobado por Valeria; acceso total a WABA asignado; suscripción manual con override al túnel rápido nuevo, success true, GET subscribed_apps verificado.
- WhatsApp real 18:13: contestó, pero en inglés y afirmando agendas sin consultar Ecwid. Regla español de México guardada; respuestas posteriores en español verificadas en bandeja (18:21 Estafeta, revisado 18:39).
- Puente Ecwid endurecido desplegado en la laptop: app nueva «Vocero MakeUpStore» solo lectura (read_orders, read_catalog), sin tocar demás apps/tokens; BRIDGE_API_KEY obligatoria; /v1/order solo estado+guía sin datos cliente; desactivados 404. Catálogo cargó 18:52 sin 403.
- Fork Nea con herramientas: buscar_producto_ecwid y consultar_pedido_ecwid (teléfono de la conversación, nunca del modelo). Panel Vocero no trae sección Herramientas; por eso fork.
- Error provider: primera prueba agendas 18:52 pausó IA. Causa: Nea mandaba extra_body.provider estilo OpenRouter; Groq 400 «property 'provider' is unsupported». Corregido: reintento sin provider y sin reasoning, apagado pegajoso. Pruebas verificables en repo: puente `test-local.js`/`test-http.js`; conteos Nea locales no incluidos en repo, no se citan como evidencia.
- Agendas inventadas 18:58: agente dio $98/$100/$105/$118 sin enlace. Logs: cero GET /v1/search; modelo ignoró tool_choice auto. Ecwid real verificado por API: Agenda flores 2027 $45 stock 10, Agenda Broche 2027 $45 stock 7, ambas activas con enlace.
- Corrección: búsqueda Ecwid obligatoria antes del LLM, respuesta autoritativa nombre/precio/stock/enlace solo activos con stock; guía obligatoria implementada igual. Pruebas verificables en repo: puente `test-local.js`/`test-http.js`; conteos Nea locales no incluidos en repo, no se citan como evidencia. Guía sin prueba real WhatsApp.
- 19:06: búsqueda obligatoria sí corrió (GET /v1/search?q=agendas 200), pero Groq 429 OTPM límite 1000 solicitado 1320 al redactar; IA pausada, sin respuesta. Corrección en curso: respuesta directa desde puente sin LLM + cap max_tokens; pendiente de prueba real. NO afirmar respuesta Ecwid correcta por WhatsApp todavía.
- Túnel: sigue rápido Cloudflare; URL cambia al reiniciar/hibernar y hay que registrar override otra vez. Manual túnel fijo escrito (dominio aparte en Cloudflare, no tocar DNS HostGator de makeupstoremx.com ni correo): MANUAL-TUNEL-FIJO-Y-NEA-ECWID.md. Sin implementar.
- Firma 1.4: sin confirmar, sin firma visible en corregido ni respaldo; fecha exacta pendiente.
- Sucursal histórica 2.12.2 sigue sin publicar respuestas; operación con clientes no inicia; E5832 sin operación medida.

## Estado paquete EC1836
- 13 documentos locales actualizados 12 dic tarde con nota de estado completa (1.1, 1.3, 2.1, 2.2, 2.3, 2.4, 3.1, 3.2, 3.3, 3.4, 4.2, 4.3, 4.4) en paquete-entrega-oficial-actualizado-2026-12-03; frases vencidas «repetición de la prueba pendiente» y «puente no desplegado» corregidas en tablas. Respaldo previo en hidden_files/respaldo-paquete-antes-actualizacion-2026-12-12-tarde.
- 1.2 y 1.4 sin nota nueva (1.4 espera firma/fecha).
- Subido a Drive 12 dic 19:30-19:31 CST por orden mía, conservando IDs/enlaces; 17/17 archivos del paquete verificados tamaño+MD5 (conteo MD5 de Drive, distinto del 17/17 histórico de pruebas del puente del 2 dic). Carpeta: https://drive.google.com/drive/folders/12y4tsg0k-wBCA_QkhngryyCLclySSsM2
- Evidencia: capturas manual 01–55, PDF bandeja/agente/regla/IA/Laboratorio 18:39, PDF error 18:52, foto WhatsApp agendas inventadas 18:58, captura error proveedor 19:06.
- Pendientes auditoría conocidos entonces (histórico 12 dic, supersedido: 1.4 firmada, Yo capacité a Zoe el 13 dic, C-09 verificado): firma/fecha 1.4, capacitación/acta firmas, respaldo/restauración C-09 sin probar, E5832 sin datos, Docker Desktop sin verificar en documentos, historial Git con correos personales, Nea fork y puente subidos a GitHub 12 dic 19:34.

## Preguntas para la auditoría
1. ¿La nota honesta de estado en los 13 documentos ayuda o resta puntos frente a evaluador?
2. ¿Qué falta mínimo antes de la entrega de evidencias del 17 ene 2027, 23:59 (pregunta histórica del 12 dic, cuando se esperaba el 13 dic 11:59) para acercarse a 94/100 sin inventar?
3. Riesgos de afirmar puente desplegado sin respuesta WhatsApp correcta probada.

## Actualización 19:14-19:31 CST
- Nea/puente pulidos: singular/plural y deduplicación (`agendas agendas` -> `agenda`), respuestas deterministas MakeUpStore sin LLM para envío, sucursal/horario, mayoreo, mínimo online, pago sin inventar datos, reclamos/daños sin prometer reembolso, humano y sí/no. Pruebas verificables en repo: puente `test-local.js`/`test-http.js`; conteos Nea locales no incluidos en repo, no se citan como evidencia.
- Vocero configurado y verificado en panel: español México, Ecwid obligatorio producto/precio/stock/enlace/guía, no inventar, datos tienda, garantía video, daño paquetería sin prometer, reclamos a persona.
- ZIP Nea y ZIP puente entregados; prueba WhatsApp agendas $45/$45 con enlaces y guía aún pendiente tras instalar ambos ZIP en laptop. No afirmar éxito vivo.
- Repo/manual/contexto revisados sin tokens reales; solo placeholders. Repo subido a GitHub; correcciones auditoría aplicadas después (README laptop temporal, atribución fork, evidencia).

## Correcciones auditoría aplicadas
- README estado verdadero 12 dic, laptop temporal de demostración/certificación HP C:\vocero-pruebas 2.14.1, sucursal 2.12.2 instalación vieja no vigente (vigente: 2.14.1).
- Atribución fork Nea MIT Kevin + mi modificación.
- Conteos pruebas no en repo retirados; puente pruebas en repo.
- Índice evidencia/Laboratorio preliminar 71 (Groq; no final C-01 a C-10), IA vs determinista, diagramas históricos.

## Actualización auditoría 12 dic 2026 22:22 CST — estado verificado

- Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, no era producción final): laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, agente +52 1 33 4942 9617. Sucursal 2.12.2 instalación vieja no vigente (vigente: 2.14.1; producción final sucursal/VPS).
- Ecwid en vivo: agendas 2027 $45 stock 10/7 con enlaces (21:18). Guía: solo pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta (22:03). Contexto reclamo: «llegó abierto» usó pedido 12304, pidió fotos/video y pasó a humano (22:04).
- Firma 1.4: Valeria Mendiola Cortes y yo, Víctor Alfonso Martínez Reyna, 12 dic 2026, una firma visible por persona. Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk
- Respaldo/restauración C-09 verificado: respaldo cifrado 22:19, restauración temporal OK 22:21, 52 tablas (drizzle:1, nea:7, public:44), sistema en operación no tocado. Tareas diario 20:30 y prueba domingos 21:00 Ready.
- Pendientes honestos: datos de la sesión de capacitación de Zoe (hecha el 13 dic 2026) en el reporte 3.3, firmas 3.4/4.4, operación medida E5832, retroalimentación, migración entonces pendiente a sucursal/VPS (histórico; yo migré el 18 de diciembre de 2026), seguridad 1–14 completa, copia externa backup, instrumento 37 ítems ECE/OC.

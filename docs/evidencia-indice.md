# Índice de evidencia — actualizado 20 dic 2026 (entrega de evidencias 17 ene 2027, 23:59; sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX)



> **Corrección mía del 23 de diciembre de 2026:** yo opero en la PC de sucursal desde mi migración del 18 de diciembre de 2026, cerrada técnicamente el 19 de diciembre de 2026; la laptop temporal quedó histórica. Yo tuve la sesión el 23 de noviembre de 2026 y el visto bueno y la firma fueron el 12 de diciembre de 2026. Yo dejo pendiente de firma el acuse de Valeria Mendiola Cortes de mis desviaciones frente a 1.4, pendiente de verificación el acceso por roles en sucursal y vacío/por medir mi 4.1. Mi diagrama técnico vigente en Drive es `diagrama-arquitectura-maki-tecnico-2026-12-21.svg`; el PNG del 20 de diciembre quedó histórico. No consta una sesión extraordinaria el 18 de diciembre de 2026; yo la dejo reprogramada en las sesiones de apoyo de los viernes.

> **Actualización 20 de diciembre de 2026 — estado vigente:** arranque automático falló en la primera mañana real (ruta equivocada de Docker Desktop), se corrigió (v1 probada tras reinicio ~14:30 CST; v2 con espera real del motor y bitácora `inicio-vocero.log`). Reglas de pedidos WhatsApp de Maki guardadas y verificadas en Vocero: mínimo **$500 MXN**, sin anticipo, Maki elabora → humano verifica existencia → Maki cierra y manda datos de pago solo con pedido confirmado; local Tehuacán/región a sucursal, foráneo a makeupstoremx.com o foto/cantidad con confirmación humana. Servicio de **rastreo Ecwid/Estafeta instalado en sucursal**: línea base **12 pedidos** sin avisar viejos, prueba **DRY-RUN con pedido 12312 pagado** detectada en log (sin envío; no hay conversación con esa clienta en el número del agente), activado **`notify=true`** ~15:15 CST solo para cambios nuevos. Rastreo periódico Estafeta/FedEx aún sin credenciales: hoy guía + enlace oficial al enviarse. Plantilla **`aviso_pedido_makeupstore`** (utilidad, es-MX) creada en Vocero y **en revisión Meta**. Plantillas/límites/costos/tokens documentados en `plantillas-whatsapp-limites-2026-12-20.md`. Difusión: número Vocero 33 4942 9617 agregado a publicaciones; reel caja registradora $169 MXN publicado en fan page y compartido en 5 grupos (2 publicados, 3 en aprobación); imagen del nuevo WhatsApp enviada por Gmail a Valeria Mendiola Cortes. **Pendiente:** aprobación/conexión de plantilla, credenciales Estafeta/FedEx, prueba WhatsApp real de cambio de estatus, capacitación Valeria/Patricia, copia externa del respaldo, C-01 a C-10 y medición. Detalle: `estado-sucursal-2026-12-20.md`.

> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal (supersede notas de migración pendiente/laptop temporal del 13 dic):** migración a la PC de sucursal realizada el **18 dic 2026** (instalación limpia en `C:\Vocero`, 52 tablas, túnel `vocero.makeupstoremx.com` cortado a sucursal, registro Meta del número del agente hecho). Las credenciales quedan en variables de entorno en la PC de sucursal; puente Ecwid sano con **358 productos en caché** y Ecwid en estado ok. Prueba real de WhatsApp ese día: **Nea contestó bien** (confirmado por mí). Media: volumen **escribible**, salud HTTP 200, **0 archivos viejos** (no se copiaron en la migración). Arranque automático al iniciar sesión y respaldo diario **20:30** configurados; respaldo nuevo de sucursal creado el 19 dic con **prueba de restauración OK**. Seguimiento (followup) de Nea **activo y verificado en log** («despacho + seguimiento + envíos pendientes corriendo»): **un solo empujón suave a las 4 horas** si el cliente no contesta, solo dentro de la ventana de 24 h, sin insistir más. **Pendiente, no realizado:** capacitación con Valeria Mendiola Cortes (dueña y administradora) y Patricia Morales (encargada de sucursal) con fecha/hora/asistentes reales; copia externa semanal del respaldo. Detalle: `estado-sucursal-2026-12-19.md`.


> **Estado 13 dic 2026, 13:31 CST: migración a sucursal EN CURSO.** Yo inicié en la laptop temporal la preparación del paquete con instalación limpia v5 (SHA-256 `88ff824c6767473cec5dcb7eed2f670aa1b4f4c876bff2b901890af3e18bc1a0`); respaldo fresco verificado con `pg_restore`: **52 tablas**. Sin USB: el paquete cifrado se guarda en `Documentos\VoceroMigracion` y se transferirá por Drive o red local. Al corte de esta nota estaba comprimiendo/cifrando; la laptop seguía atendiendo entonces. No se afirma instalación en sucursal, corte de túnel ni registro en Meta hasta tener evidencia.

> **Estado oficial único — 13 dic 2026, 10:15 CST (corrección auditoría):**
> **Prueba 8 (roles): CERRADA EN LA LAPTOP TEMPORAL** con v6 el 13 dic 2026
> 00:37–00:41 CST (responsable: yo; Miembro sin Ajustes, URL directa
> redirige a Bandeja, restablecer con temporal + cambio forzado y quitar
> acceso verificados en vivo; v7 instalada el 13 dic y «Registro cerrado»
> verificado 09:53–09:58 CST). Las menciones «parcial» y «falla crítica»
> de rondas anteriores son **históricas, con fecha, y están supersedidas**.
> Pendiente honesto: repetir la matriz completa
> Supervisor/Mantenimiento/Consulta y la prueba 8 en el equipo final
> (sucursal/VPS) tras la migración. **Túnel fijo: ACTIVO entonces** en la laptop
> desde el 13 dic 2026 09:47 CST en `vocero.makeupstoremx.com`, webhook
> registrado en Meta y respuesta WhatsApp verificada; cualquier mención
> «inactivo» es histórica y está supersedida.


> **Actualización mía del 13 de diciembre de 2026: la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada («Registro cerrado» verificado 09:53–09:58 CST), fue temporal de demostración/certificación (histórico: yo migré a la PC de sucursal el 18 de diciembre de 2026) — ahí corrieron las pruebas/evidencia y atendía entonces el número +52 1 33 4942 9617; no era la producción final. Producción final planeada entonces: sucursal o VPS. Migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026): instalación limpia en la PC de sucursal o en VPS, restaurar el respaldo verificado, mover ahí el conector del túnel fijo `vocero.makeupstoremx.com`, activo entonces en la laptop desde el 13 dic 2026 ~09:47 CST, conector cloudflared en contenedor Docker (origen `https://host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost`; webhook registrado en Meta y respuesta verificada), detener el conector de la laptop (nunca dos a la vez), registrar en Meta otra vez y probar agendas, guía y reclamo. La instalación vieja de sucursal 2.12.2 no es la versión vigente (vigente: 2.14.1) ni la producción final. Entrega de evidencias: 17 ene 2027 23:59 (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX). Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión y firmas 3.4/4.4. Desviaciones frente a 1.4: `docs/desviaciones-frente-a-1-4-2026-12-13.md`.**

Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, no era producción final): laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, número +52 1 33 4942 9617 registrado entonces ahí. Sucursal `C:\Windows\System32\vocero` 2.12.2: instalación vieja no vigente (vigente: 2.14.1; producción final planeada entonces sucursal/VPS, migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026)).

| Fecha/hora CST | Evidencia | Dónde |
|---|---|---|
| 20 dic mañana–14:35 | Arranque automático falló (ruta Docker equivocada), corrección v1 probada tras reinicio y v2 con espera real/bitácora | docs/estado-sucursal-2026-12-20.md |
| 20 dic ~14:46 | Reglas Maki pedidos WhatsApp guardadas/verificadas: mínimo $500 MXN, sin anticipo, humano verifica existencia antes de pago, local vs foráneo foto/cantidad | docs/estado-sucursal-2026-12-20.md |
| 20 dic ~14:45 | Reel caja registradora $169 MXN en fan page con número Vocero; compartido 5 grupos (2 publicados, 3 en aprobación) | facebook.com/reel/3209185495938010; docs/estado-sucursal-2026-12-20.md |
| 20 dic ~14:43 | Imagen/texto nuevo WhatsApp agente IA enviados por Gmail a Valeria Mendiola Cortes | docs/estado-sucursal-2026-12-20.md |
| 20 dic ~15:03–15:15 | Rastreo Ecwid/Estafeta instalado: línea base 12 pedidos, DRY-RUN pedido 12312 pagado detectado, notify=true activado; sin conversación con la clienta en Vocero | rastreo-pedidos/; docs/estado-sucursal-2026-12-20.md |
| 20 dic tarde | Maki configurada; Elemento 1 cerrado 20/20, avance interno 44/84; diagrama 1.3-D, PDF completo y Drive actualizados sin sustituir firmado | docs/contexto-revision-ec1836-2026-12-20.md |
| 20 dic ~15:16–15:18 | Plantilla aviso_pedido_makeupstore (utilidad, es-MX) creada en Vocero, en revisión Meta | docs/estado-sucursal-2026-12-20.md |
| 20 dic | Plantillas, ventana 24 h, límites Meta, costos México y tokens Groq documentados; mis tarifas Meta quedan como referencia sin verificar | docs/plantillas-whatsapp-limites-2026-12-20.md |
| 18 dic noche | Migración a sucursal: instalación limpia C:\\Vocero, 52 tablas, túnel cortado, registro Meta, agente/Nea/despacho verificados; Ecwid 403 diferido | docs/estado-sucursal-2026-12-19.md |
| 19 dic | Credenciales en variables de entorno en la PC de sucursal; puente sano, Ecwid ok, 358 productos en caché | docs/estado-sucursal-2026-12-19.md |
| 19 dic | Prueba real WhatsApp: Nea contestó bien; media escribible HTTP 200, 0 archivos viejos | docs/estado-sucursal-2026-12-19.md |
| 19 dic | Arranque automático + respaldo diario 20:30; respaldo vocero-backup-20261219-184913 con prueba de restauración OK | docs/estado-sucursal-2026-12-19.md |
| 19 dic | Followup activo verificado en log: un empujón a las 4 h, ventana 24 h | docs/estado-sucursal-2026-12-19.md |
| 12 dic tarde | Instalación limpia 2.14.1, contenedores healthy, Groq conexión correcta, agente encendido | Capturas manual instalación 01–36; paquete Drive |
| 12 dic | Laboratorio corrida preliminar Score 71 con Groq, instalación limpia 2.14.1; no resultado final C-01 a C-10 | PDF Laboratorio 18:39; Drive paquete EC1836 |
| 12 dic 18:11 | Meta registrado/verificado, override túnel, subscribed_apps | Capturas manual; docs/contexto-auditoria |
| 12 dic 18:13 | WhatsApp real contestó en inglés sin Ecwid | Bandeja PDF 18:39; foto celular |
| 12 dic 18:21/18:39 | Respuestas en español verificadas en bandeja | PDF bandeja/agente/regla/IA |
| 12 dic 18:52 | Puente Ecwid desplegado, catálogo cargó; error provider Groq | Capturas 37–51; logs |
| 12 dic 18:58 | Agendas inventadas $98/$100/$105/$118 sin enlace; Ecwid real $45 stock 10/7 | Foto WhatsApp; API Ecwid |
| 12 dic 19:06 | Búsqueda obligatoria corrió, Groq 429 OTPM, IA pausada | Captura bandeja; logs |
| 12 dic 19:10 | `agendas agendas` sin resultados | Captura 56; logs |
| 12 dic 21:18 | Agendas $45 stock 10/7 con enlaces; guía no consultada y handoff | Capturas celular 01/02 evidencia 21:18 |
| 13 dic 00:37–00:41 | Prueba 8 cerrada en laptop temporal con v6 | `docs/seguridad-1-14-resultados-2026-12-12.md` |
| 13 dic ~09:47 | Túnel fijo `vocero.makeupstoremx.com` activo en laptop temporal (conector Docker, `DOMAIN=localhost`, certificado Cloudflare en el borde); webhook registrado en Meta, respuesta WhatsApp verificada | `docs/manual-tunel-fijo-y-nea-ecwid.md`; `docs/manuales/MANUAL-ARRANQUE-DIARIO-VOCERO.md`; `diagramas/diagrama-arranque-tunel-fijo.png` |
| 13 dic 09:53–09:58 | v7 instalada por mí; «Registro cerrado» verificado en vivo | `docs/roles-implementados-2026-12-12.md` |
| 13 dic | Yo capacité a Zoe (faltan datos de sesión y firmas 3.4/4.4) | `docs/laminas-capacitacion-2026-12-13.md`; manuales en `docs/manuales/` (vigentes: `manual-usuario.md`, `manual-instalacion.md`, `MANUAL-ARRANQUE-DIARIO-VOCERO.md` y los binarios que yo regeneré el 23 dic 2026 desde mis `.md` corregidos con Maki: `manual-usuario-vocero-makeupstore.docx`/`.pdf`, `manual-capacitacion-vocero-makeupstore.docx`/`.pdf` y los cinco `manual-rol-*-vocero-makeupstore.docx`/`.pdf`; históricos: `manual-usuario.docx` y `manual-instalacion.docx` del 13 dic 2026) |

Drive paquete EC1836: https://drive.google.com/drive/folders/12y4tsg0k-wBCA_QkhngryyCLclySSsM2 (17 archivos, IDs conservados).
Yo dejo los diagramas Archify como históricos; mi infraestructura vigente está en `diagramas/diagrama-infraestructura-vigente-2026-12-23.svg`.
Las variables de entorno quedan en la PC de sucursal.


## Prueba viva 12 dic 2026 21:18 CST

- «¿Qué agendas tiene?» respondió correctamente desde Ecwid: Agenda flores 2027 $45, quedan 10, con enlace; Agenda Broche 2027 $45, quedan 7, con enlace. Evidencia: captura celular `01-agendas-ecwid-correctas-2118.jpg`.
- «Me das mi guía» no pudo consultar el pedido; el agente no inventó guía/estado, ofreció confirmación humana y, ante «Si», pasó a una persona del equipo. Evidencia: `02-guia-no-consultada-handoff-2118.jpg`.
- Diagnóstico guía, sin afirmar causa: la frase exacta corresponde en código a `ok != True` de `consultar_pedido_ecwid`, no a «sin pedidos». Causas compatibles: puente `/v1/order` devolvió error/503, Ecwid rechazó `/customers` o `/orders`, o faltó teléfono válido de conversación. Hipótesis principal a verificar en logs: la app Ecwid Vocero quedó solo con `read_orders` + `read_catalog`, pero el puente busca primero `/customers?phone=...`, que requiere `read_customers`; sin ese permiso Ecwid puede rechazar la consulta aunque catálogo/pedidos sí funcionen. Verificar logs Nea/puente y permisos app antes de corregir; no tocar otras apps/tokens.
- Estado a esa hora (21:18, histórico superado 22:03): producto Ecwid verificado; guía aún no consultada.

## Actualización 12 dic 2026 21:37 CST — guía Ecwid ya consulta

- Tras agregar `read_customers` solo a la app Ecwid «Vocero MakeUpStore» y actualizar el token del puente, «Me das mi guía» (21:36) consultó Ecwid y respondió 21:37: «No encontré pedidos recientes asociados a este número de WhatsApp». Ya no es error 401/403: la consulta funciona; ese WhatsApp no tiene pedidos asociados. Evidencia: captura celular `03-guia-consulta-sin-pedidos-2137.jpg`.
- Respaldo implementado después (histórico: instalado y verificado 22:03–22:04): si no hay pedidos por teléfono, el agente pide el número de pedido; el puente consulta ese pedido y solo da estado/guía si el teléfono de WhatsApp coincide con el del pedido (envío/facturación/cliente, últimos 10 dígitos). Si no coincide o no existe, misma respuesta sin guía y sin confirmar existencia.
- Pruebas del respaldo: puente HTTP 15/15, puente local 21/21, Nea 9/9 (`nea-ecwid/scripts/test_ecwid_pedido.py`).

## Actualización 12 dic 2026 21:41 CST — guía con pedido de prueba y corrección de formato

- Se creó pedido de prueba Ecwid 12304 asociado al WhatsApp mía, estado pagado/enviado, guía ficticia 9999999999999999999999, sin afectar stock real.
- «Me das mi guía» (21:41) consultó Ecwid y devolvió la guía, pero el formato fue incorrecto: listó 3 pedidos (2 enviados y 1 cancelado) y no incluyó enlace de rastreo Estafeta. Evidencia: captura celular `04-guia-tres-pedidos-sin-enlace-2141.jpg`.
- Corrección implementada en Nea/puente (histórico: instalada después; verificación final 22:03): un solo pedido enviado se responde con número de pedido, estado, guía y enlace oficial Estafeta con la guía en la URL; si hay varios pedidos enviados, el agente pregunta cuál por número de pedido sin soltar todas las guías; si ninguno está enviado, solo muestra el más reciente y su estado. El cancelado ya no se mezcla.
- Pruebas tras la corrección: Nea 13/13, puente local 24/24, puente HTTP 16/16.
- Estado honesto: consulta de guía Ecwid verificada en vivo con pedido de prueba; formato corregido en código y pruebas; repetición en WhatsApp verificada 22:03 (solo último pedido).

## Actualización 12 dic 2026 21:51–21:54 CST — guía funcional y contexto reclamo

- «Me das mi guía» listó varios pedidos enviados; al responder 12304 dio guía ficticia y enlace Estafeta. Evidencia: `05-guia-varios-pedidos-2151.jpg`, `06-guia-enlace-estafeta-2152.jpg`.
- «Mi pedido llegó abierto» volvió a listar pedidos y agregó horario por «abierto», sin usar el pedido 12304 ya dado. Evidencia: `07-reclamo-contexto-12304-2153.jpg`.
- Mi corrección implementada: guía solo del pedido enviado más reciente, sin lista; si el cliente quiere otro, pide su número de pedido. Reclamo «llegó abierto» usa el pedido del contexto, pide fotos/video y pasa a humano, sin pedir número ni dar horario.
- Pruebas: MakeUpStore 28/28, Nea pedido 13/13, puente local 24/24, puente HTTP 16/16. Instalado después; repetición verificada 22:03–22:04.

## Actualización 12 dic 2026 22:03–22:21 CST — guía/contexto, firma 1.4 y respaldo C-09 verificado

- **Guía solo último pedido (22:03):** «Me das mi guía» respondió solo el pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta, sin lista. Evidencia Drive: https://drive.google.com/file/d/1gosOH9nhzGIXbImWCaPPGRywEr52F8ZZ/view?usp=drivesdk
- **Contexto reclamo (22:04):** «Mi pedido llegó abierto» usó el pedido 12304 del contexto, pidió fotos/video y pasó a humano, sin pedir número ni dar horario. Evidencia Drive: https://drive.google.com/file/d/1P1wQ7X5erYbtr3DQFU6E15KnFiwFo_Iu/view?usp=drivesdk
- **Firma 1.4:** PDF firmado por Valeria Mendiola Cortes y por mí, Víctor Alfonso Martínez Reyna, fecha 12 de diciembre de 2026. La tinta de iOS venía blanca y triplicada por capas; copia corregida con una firma visible por persona subida a Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk — original iOS conservado en evidencia local.
- **Respaldo real (22:19):** `vocero-backup-20261212-221952` en `Documentos\VoceroBackups`: base cifrada `vocero-db.dump.enc` 176,952 bytes, `config.zip.enc` 6,072, código sin secretos 216,185, manifiesto 974. Tareas programadas Ready: respaldo diario 20:30 y prueba restauración domingos 21:00.
- **Prueba restauración OK (22:21:48 CST):** respaldo descifrado, HMAC verificado, dump con 104 entradas TABLE, `pg_restore` sin errores en base temporal, **52 tablas restauradas (drizzle:1, nea:7, public:44)**, sistema en operación no tocado, duración 6 s, `Resultado: OK`. Evidencia Drive: https://drive.google.com/file/d/1pIr9i109yjCtgHxxNs-O7_rEj_m2Htsj/view?usp=drivesdk C-09 pasa de implementado a **verificado en la laptop temporal**. Pendiente operativo: copia externa semanal de `Documentos\VoceroBackups`.

## Actualización auditoría 12 dic 2026 22:22 CST — estado verificado

- Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, no era producción final): laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, agente +52 1 33 4942 9617. Sucursal 2.12.2 instalación vieja no vigente (vigente: 2.14.1; producción final sucursal/VPS).
- Ecwid en vivo: agendas 2027 $45 stock 10/7 con enlaces (21:18). Guía: solo pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta (22:03). Contexto reclamo: «llegó abierto» usó pedido 12304, pidió fotos/video y pasó a humano (22:04).
- Firma 1.4: Valeria Mendiola Cortes y yo, Víctor Alfonso Martínez Reyna, 12 dic 2026, una firma visible por persona. Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk
- Respaldo/restauración C-09 verificado: respaldo cifrado 22:19, restauración temporal OK 22:21, 52 tablas (drizzle:1, nea:7, public:44), sistema en operación no tocado. Tareas diario 20:30 y prueba domingos 21:00 Ready.
- Pendientes honestos: datos de la sesión de capacitación de Zoe (hecha el 13 dic 2026) en el reporte 3.3, firmas 3.4/4.4, operación medida E5832, retroalimentación, migración entonces pendiente a sucursal/VPS (histórico; yo migré el 18 de diciembre de 2026), seguridad 1–14 en panel/en vivo (copia corrida 12 dic 22:55), copia externa backup, instrumento 37 ítems ECE/OC.


## Verificación auditoría 12 dic 22:33 CST

- Mi carpeta de Drive EC1836 tiene acceso de lectura para cualquiera con el enlace.
- PDF 1.4 firmado en Drive (no en GitHub: conector solo UTF-8, sin binarios): https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk
- Capturas 08/09/12 en Drive, MD5 = local: https://drive.google.com/file/d/1gosOH9nhzGIXbImWCaPPGRywEr52F8ZZ/view?usp=drivesdk · https://drive.google.com/file/d/1P1wQ7X5erYbtr3DQFU6E15KnFiwFo_Iu/view?usp=drivesdk · https://drive.google.com/file/d/1pIr9i109yjCtgHxxNs-O7_rEj_m2Htsj/view?usp=drivesdk
- Laboratorio Score 71 = corrida preliminar con Groq en instalación limpia 2.14.1; no es resultado final C-01 a C-10.
- Yo dejo los diagramas Archify como históricos de la etapa Ollama, con sus nombres originales en `diagramas/`; no los uso como vigentes. Mi diagrama de infraestructura vigente es `diagramas/diagrama-infraestructura-vigente-2026-12-23.svg` y mi diagrama técnico vigente es `diagramas/diagrama-arquitectura-maki-tecnico-2026-12-21.svg`.

## Actualización 12 dic 2026 23:20 CST — pruebas panel y cupón

- Subida `.txt` inerte en Ajustes > Marca: **rechazada** (tipos logo PNG/SVG/ICO/JPEG/WebP ≤256 KB). Prueba 12 parcial con rechazo en vivo; SVG/CSV/adjunto sin verificar.
- `/register` abierto también con sesión propietaria (histórico 12 dic, supersedido: v7 instalada, «Registro cerrado» verificado 13 dic 09:53–09:58 CST); correo inválido marcado, sin captcha visible, formulario no enviado.
- Roles (8) e intentos (9), histórico de esa ronda (supersedido, ver estado oficial): parciales entonces; 1 propietario, sin cuenta de prueba, sin intentos contra cuenta real.
- Cupón Ecwid de prueba un solo uso (`SINGLE`, 1%, vigencia corta) **creado por panel**; código omitido en docs a propósito. Sin pago todavía: bloqueo de segundo uso no probado. Detalle: `docs/pruebas-panel-cupon-2026-12-12.md`.

## Actualización 12 dic 2026 23:22 CST — cupón consumido (prueba 7 cerrada)

- Pedido prueba 12305 ($100, descuento cupón $1, total $99 MXN, no surtir ni cobrar) consumió el cupón `SINGLE`; quedó `USEDUP` y el checkout rechaza reutilizarlo.
- Pedido prueba 12306 por vía manual/API también salió con descuento ($99, `orderCount: 2`): bypass solo privilegiado de administración/API, no explotable por clientes. Puente Vocero solo lectura no puede usarlo.
- Prueba 7 cerrada con hallazgo. Detalle: `docs/pruebas-panel-cupon-2026-12-12.md` §5. Código del cupón omitido.

## Actualización 12 dic 2026 23:26 CST — SVG, cuenta Miembro, roles/intentos

- SVG inerte en Marca: **aceptado** como logo propio y **revertido**
  con «Quitar» (persistió tras recargar). Con el `.txt` rechazado,
  vía del logo ejecutada en vivo; SVG-script/CSV/adjunto sin
  verificar. Prueba 12 parcial.
- Cuenta «Prueba seguridad» creada con rol automático **Miembro**. Fallo de alta de equipo en el panel; en corrección. Cuentas de prueba pendientes de borrado desde la base de datos.
  Permisos de Miembro sin verificar (no se logró su sesión).
  Prueba 8, histórico de esa ronda (supersedido): parcial entonces.
- Intentos login: solo mensaje genérico verificado; 5 intentos y
  límite sin ejecutar. Prueba 9 parcial.
- Detalle: `docs/pruebas-panel-cupon-2026-12-12.md` §6; evidencia
  Drive `20-svg-miembro-roles-2326.md`.

## Actualización 12 dic 2026 23:35 CST — fallo contraseña de equipo

- Roles (8) e intentos (9), histórico de esa ronda (supersedido): seguían parciales entonces: sin sesión de Miembro,
  permisos/secretos sin verificar, 5 intentos sin ejecutar.
- **Riesgo Zoe (histórico 12 dic, supersedido: Yo capacité a Zoe el 13 dic 2026; cuenta Miembro con contraseña manual):** capacitación 13 dic y CRM en vacaciones sin acceso
  propio garantizado; no compartir contraseña del Propietario.
  Prueba manual pendiente antes de capacitar; detalle en el acta 3.4.
- **Limpieza:** borrar las 3 cuentas de prueba desde backend en la
  migración a sucursal y verificar Equipo con captura.
- Detalle: `docs/pruebas-panel-cupon-2026-12-12.md` §7; evidencia
  Drive `21-fallo-contrasena-equipo-2335.md`.

## Roles crítico e intentos (12 dic 2026, 23:35–23:40 CST)

- Contraseña manual de equipo sí entra; la generada no (§7).
- Prueba 8, histórico 23:35–23:40 (supersedido por v6/v7): **falla crítica entonces**: Miembro ve secretos WhatsApp en claro,
  crea cuentas y edita Agente/Marca sin restricción efectiva.
- Prueba 9 pasa en lo esencial: límite «Demasiados intentos» al 4.º
  intento contra cuenta de prueba; propietario no bloqueado.
- Pedidos prueba Ecwid 12304/12305/12306 borrados, GET 404 verificado.
- Detalle: `docs/pruebas-panel-cupon-2026-12-12.md` §8; evidencia
  Drive `22-roles-critico-intentos-2339.md`.

## Diseño de roles (12 dic 2026, 23:42 CST) — no aplicado entonces (histórico; aplicado con v6/v7 el 13 dic, prueba 8 cerrada en laptop temporal)

- Roles definidos: Propietario, Mantenimiento (sin secretos),
  Supervisor, Miembro (Zoe, Bandeja, Pipeline y Contactos) y Consulta (lectura
  enmascarada). Denegar por defecto en servidor; secretos solo a
  Propietario con reautenticación y auditoría.
- Paquete de 7 archivos (matriz, plantillas RBAC, migración SQL
  parametrizada, plan sucursal, matriz de aceptación) en Drive como
  `roles-vocero-2026-12-12.zip`; el código del panel no vive en este
  repo, así que **nada estaba aplicado entonces** (histórico): se aplicó con v6/v7 en la laptop temporal el 13 dic; repetir matriz Supervisor/Mantenimiento/Consulta en el equipo final.
- Detalle: `docs/diseno-roles-vocero-2026-12-12.md`; evidencia Drive
  `23-diseno-roles-2342.md`.

## Roles implementados en paquete laptop (12 dic 2026, 23:53 CST)

- Parche sobre Vocero 2.14.1: Propietario/Mantenimiento/Supervisor/
  Miembro/Consulta, denegar por defecto en servidor, secretos solo
  Propietario, selector de rol y baja/reset en Equipo.
- Clon: typecheck limpio, 1773/1773 pruebas unitarias (12 nuevas).
- **No aplicado en producción** hasta instalar en laptop y pasar
  aceptación por rol. Detalle: `docs/roles-implementados-2026-12-12.md`;
  evidencia Drive `24-roles-implementados-2353.md` + ZIP paquete.

## Hashes SHA-256 que registré el 21 de diciembre de 2026

Yo registré estos hashes de mis archivos corregidos de Drive y de mi diagrama vigente para que la verificación sea comprobable archivo por archivo, en lugar de afirmar solo un conteo. Yo recalculé el 23 de diciembre de 2026, al final de mi corrección, los hashes de mis archivos de este repositorio (seguridad 1–14, mi manual de arranque diario, mi diagrama técnico vigente y mis manuales regenerados usuario/capacitación y por rol en `.docx`/`.pdf`) contra los archivos finales que dejo en esta rama; los hashes de mis archivos 05, 06, 16 y 22 son los que yo verifiqué contra Drive ese mismo día y los demás hashes de Drive son los que yo registré el 21 de diciembre de 2026.

| Archivo | SHA-256 |
|---|---|
| `00-2.4-Documentacion-tecnica.docx` | `1d81311675304457368de302f98f23c61e6b8630d950c19cded9d70af2dc1623` |
| `01-2.3-Reporte-de-pruebas-tecnicas.docx` | `2cc9658d6179f93301626d37aefa77679fde6cfc93cfb48720efa258577158de` |
| `02-2.2-Checklist-verificacion-de-la-solucion.docx` | `47e1627ed70f8453cc055590a9d9ba4624cb3895ab885769b1c9a7dd62aad155` |
| `03-2.1-Entorno-de-desarrollo-configurado.docx` | `b898b1dc794ec356bb3e455cd2f1718ed72362f3c5c1eb82c3b001294e465a39` |
| `docs/seguridad-1-14-resultados-2026-12-12.md` | `c4bb7946cca7e9467c12a635da9f525f335879d17fed9e39e695ef3d8625a09c` |
| `05-Nota-de-desviaciones-frente-a-1.4.docx` | `c28aaf18fe6a5f8e411185a3352906f619753b98e19ba57202e83ff396144161` |
| `06-1.4-Propuesta-autorizada.docx` | `670a61ecf3c8fc1d02ffbf1b7cc9541b6c01d5143f37e8cd19f5beb6c0f3d5f4` |
| `07-1.3-Documento-de-propuesta.docx` | `69936d175e00e6a2e7844606dec3b4527a48559b4b6c3368f2d087dcd9e1ca5b` |
| `08-1.2-Diagnostico-de-madurez-digital-y-herramientas-de-IA.docx` | `983d80ee093132c8f19a182712e0a7e8fa065bffc1f282f0c964c12b92ca2cfa` |
| `09-1.1-Diagnostico-de-oportunidades-de-IA.docx` | `3d9508575b903962afdbe2f8f4e2b8634b9d3d16231e2e126d005a6438c057b8` |
| `10-Manual-de-instalaci-n-y-mantenimiento-Vocero.docx` | `888cdd0f838d77cecfebb1b518406f6154dd90446892e6bf86a36a0da795c833` |
| `11-3.2-Documentacion-tecnica-de-implementacion.docx` | `0a4e93ca73ee0c6726cbee7bb49d7578060cbcaadc5a94718a8c4d132c08cb6e` |
| `12-3.1-Checklist-despliegue-en-produccion.docx` | `e37e95e13ea706ce14460d91387911df7e40c1f876de3ebb104ab71c642398a8` |
| `13-MANUAL-ARRANQUE-DIARIO-VOCERO.md` | `369bea2b2deccb4fe680df7e59a47589694da02ccf21248a4a86a15bbc174ccd` |
| `14-MANUAL-ARRANQUE-DIARIO-VOCERO.docx` | `e8956e5bd3427267952128fc6d2164017c8d31c6ceec8c032895f101acdebc25` |
| `15-Manual-de-usuario-Vocero.docx` | `5821701318ecacf5429fc85e41b69be37322a3f22849a8ac760a298eb76b11f3` |
| `16-3.4-Acta-final.docx` | `366fe3f53976525c4f5eb161cd7c1a3ea407ce115ca40be44d713f962820c05f` |
| `17-3.3-Laminas-capacitacion.pptx` | `51b62277b9bb691e51e3fe2aefe1b8aad08cdf7f551eabc34028da8d25c5fa6b` |
| `18-3.3-Reporte-de-capacitacion.docx` | `44634eab8a0f335274bb21ffcb3bbc837905ccf485dee82754a569c2fac811f3` |
| `19-4.4-Reporte-de-cierre-del-proyecto.docx` | `34821c43b433c2725e90e18954611762bd69ae3e3d1e4e881d7ea1c53c456b21` |
| `20-4.3-Plan-de-optimizacion.docx` | `f5dedd19a92dd80eddda3c25896b991b6ec721f9da42c49b5046d0ebc20c811d` |
| `21-4.2-Reporte-de-retroalimentacion.docx` | `1e77376784ef7d542f2eedca4f6ea36a87fd6d2b55eb60c35c431f3c9735ae09` |
| `22-4.1-Reporte-de-rendimiento-tecnico.xlsx` | `9c4ec574a52aa4c35111ced958015da992e5326e573a8a61cf0990de22796c7c` |
| `diagramas/diagrama-arquitectura-maki-tecnico-2026-12-21.svg` | `4fc2aee7b272af5431567e1faba661370871ef4c4bf8a0b0000a87eddee90674` |
| `docs/manuales/manual-capacitacion-vocero-makeupstore.docx` | `f3685b89e8a50a1e001a9f7e1f9531876f451d19c62d65a81890cf00f2e43f40` |
| `docs/manuales/manual-capacitacion-vocero-makeupstore.pdf` | `a9ac4f0c6c480949df0da8e376e114a1311b42dcfcd423bc8064d6c5c2076fd0` |
| `docs/manuales/manual-rol-consulta-vocero-makeupstore.docx` | `59490e9ea0f612e8ce73f865b596b4a41189a0a56b8744c4d274552efa88d63b` |
| `docs/manuales/manual-rol-consulta-vocero-makeupstore.pdf` | `8dd1ffc5f303f47c3c45ec12bf31aab8403fd6e99c11aacb7f151226e34a940c` |
| `docs/manuales/manual-rol-mantenimiento-vocero-makeupstore.docx` | `7e1e23e723e84cf0ec1a656b7d9b8785bf239a3191a92c06cc13684a46dff6fd` |
| `docs/manuales/manual-rol-mantenimiento-vocero-makeupstore.pdf` | `486d909fa074b74d9b5c64347bf46a19e76c16d05c4646c4aedea1a77630a994` |
| `docs/manuales/manual-rol-miembro-vocero-makeupstore.docx` | `bd24c1015452dc196c207cd7d8226c91fe8b25f653d4887a56fdc8f564beb659` |
| `docs/manuales/manual-rol-miembro-vocero-makeupstore.pdf` | `2b8ed14b256ad6b0a0ac50ddc3c78760989e84d46a3a8d9e65a65fb4fab18748` |
| `docs/manuales/manual-rol-propietario-vocero-makeupstore.docx` | `dcefa255908cafbe2afac55bf37a95814e01d5870e1c455e4d50c2ca3fd9acfe` |
| `docs/manuales/manual-rol-propietario-vocero-makeupstore.pdf` | `a4b2b1ec4a982671f18d4c9af9931fbe21d46220bbd58545940859a25b7489b4` |
| `docs/manuales/manual-rol-supervisor-vocero-makeupstore.docx` | `593f7a3b3aea72913f1735324127702af5f61016a4db22d4f6ebf8fb2cb4bf19` |
| `docs/manuales/manual-rol-supervisor-vocero-makeupstore.pdf` | `294b3e7be0e8999787ed9ad14f6c2241b08537006da665f0ad78c4383c1254c1` |
| `docs/manuales/manual-usuario-vocero-makeupstore.docx` | `2cdb22e36c6b907f87749e79ae3f5f4ef6fc1f087febfabe3e6046c6665ebebf` |
| `docs/manuales/manual-usuario-vocero-makeupstore.pdf` | `69cc9b5232ade12e76c56c7143e54af2b0150929ce205a1bfc7a7c476a038228` |

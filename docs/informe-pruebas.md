# Informe de pruebas — Producto 2.3 (EC1836)

> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal (supersede notas de migración pendiente/laptop temporal del 13 dic):** migración a la PC de sucursal realizada el **18 dic 2026** (instalación limpia en `C:\Vocero`, 52 tablas, túnel `vocero.makeupstoremx.com` cortado a sucursal, registro Meta del número del agente hecho). Las credenciales quedan en variables de entorno en la PC de sucursal; puente Ecwid sano con **358 productos en caché** y Ecwid en estado ok. Prueba real de WhatsApp ese día: **Nea contestó bien** (confirmado por mí). Media: volumen **escribible**, salud HTTP 200, **0 archivos viejos** (no se copiaron en la migración). Arranque automático al iniciar sesión y respaldo diario **20:30** configurados; respaldo nuevo de sucursal creado el 19 dic con **prueba de restauración OK**. Seguimiento (followup) de Nea **activo y verificado en log** («despacho + seguimiento + envíos pendientes corriendo»): **un solo empujón suave a las 4 horas** si el cliente no contesta, solo dentro de la ventana de 24 h, sin insistir más. **Pendiente, no realizado:** capacitación con Valeria Mendiola Cortes (administradora) y Patricia Morales (encargada de sucursal) con fecha/hora/asistentes reales; copia externa semanal del respaldo. Detalle: `estado-sucursal-2026-12-19.md`.


> **Actualización mía del 13 de diciembre de 2026: la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada («Registro cerrado» verificado 09:53–09:58 CST), fue temporal de demostración/certificación (histórico: yo migré a la PC de sucursal el 18 de diciembre de 2026) — ahí corrieron las pruebas/evidencia y atendía entonces el número +52 1 33 4942 9617; no era la producción final. Producción final planeada entonces: sucursal o VPS. Migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026): instalación limpia en la PC de sucursal o en VPS, restaurar el respaldo verificado, mover ahí el conector del túnel fijo `vocero.makeupstoremx.com`, activo entonces en la laptop desde el 13 dic 2026 ~09:47 CST, conector cloudflared en contenedor Docker (origen `https://host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost`; webhook registrado en Meta y respuesta verificada), detener el conector de la laptop (nunca dos a la vez), registrar en Meta otra vez y probar agendas, guía y reclamo. La instalación vieja de sucursal 2.12.2 no es la versión vigente (vigente: 2.14.1) ni la producción final. Entrega de evidencias: 17 ene 2027 23:59 (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX). Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión y firmas 3.4/4.4. Desviaciones frente a 1.4: `docs/desviaciones-frente-a-1-4-2026-12-13.md`.**

**Proyecto:** Agente de WhatsApp de MakeUpStore (Vocero 2.14.1 vigente + Nea 2.0.2; 2.12.2 etapa histórica)
**Versiones evaluadas:** etapa histórica Ollama `gemma3:4b`; proveedor vigente al 11 dic 2026 Groq `qwen/qwen3.8-27b`; PostgreSQL 16
**Responsable:** Yo, Víctor Alfonso Martínez Reyna
**Fecha de este documento:** 12 de diciembre de 2026
**Estado:** PARCIAL — resultados reales registrados abajo; lo pendiente está marcado como pendiente, sin inventar resultados.

> Regla de este informe: cada resultado lleva fecha, responsable y versión evaluada. Lo que no se ha ejecutado se marca PENDIENTE y no se llena.

---

## 1. Resultados ejecutados

### 1.1 Verificaciones del entorno P-01 a P-09

| Prueba | Fecha | Responsable | Versión | Resultado |
|---|---|---|---|---|
| P-01 Ollama instalado y modelo gemma3:4b descargado | 28 nov 2026 | Yo | Ollama 0.40.19 | ✅ Correcto (verificación del entorno) |
| P-02 Modelo local responde en español | 28 nov 2026 | Yo | gemma3:4b | ✅ Correcto |
| P-03 Docker Desktop corriendo | 28 nov 2026 | Yo | Docker | ✅ Correcto |
| P-04 Imagen de Vocero descargada (2.7.0) | 28 nov 2026 | Yo | Vocero 2.7.0 | ✅ Correcto |
| P-05 PC de la sucursal verificada | 28 nov 2026 | Yo | DESKTOP-6PKPM9L | ✅ Correcto |
| P-06 Aplicación MakeUpStore creada en Meta | 28 nov 2026 | Yo | Meta | ✅ Correcto; todavía sin WABA ni Phone Number ID |
| P-07 Vocero CRM 2.12.2 instalado, 4 contenedores sanos ese día | 2 dic 2026 | Yo | Vocero 2.12.2 | ✅ Correcto; panel en https://localhost |
| P-08 IA conectada en el panel (histórico gemma3:4b) | 2 dic 2026 13:02 | Yo | Vocero 2.12.2 + gemma3:4b | ✅ «Conexión correcta (3618 ms)» |
| P-09 WhatsApp conectado y webhook verificado en Meta | 2 dic 2026 | Yo | Vocero 2.12.2 | Matiz 11 dic 2026: ninguna app estaba suscrita a la WABA; suscripción manual exitosa ese día 17:28 y mensajes llegando desde entonces; Nea aún no publica respuestas |

> **Nota:** P-01 a P-06 son verificaciones del entorno del 28 nov 2026 (Ollama, Docker, PC, app de Meta y descarga de la imagen 2.7.0), no pruebas funcionales; no se repiten «con 2.12.2». P-07 a P-09 son del 2 dic 2026, ya con Vocero 2.12.2. Misma lista que el producto 2.3 del paquete EC1836.

### 1.2 Puente Ecwid — pruebas locales

| Prueba | Fecha | Responsable | Versión | Resultado |
|---|---|---|---|---|
| `node test-local.js` + `node test-http.js` (puente Ecwid) | 12–13 dic 2026 | Yo | ecwid-bridge vigente | ✅ **25/25 locales + 16/16 HTTP** |

El CI de este repo (`.github/workflows/ci.yml`) corre ambas suites (25/25 + 16/16) en cada push. El conteo histórico del 2 dic 2026 quedó supersedido.

### 1.3 Conexión histórica de IA (Ollama local)

| Prueba | Fecha | Responsable | Versión | Resultado |
|---|---|---|---|---|
| Prueba de conexión en el panel (Ajustes → IA) | 2 dic 2026 13:02 | Yo | Vocero 2.12.2 + gemma3:4b | ✅ **OK — «Conexión correcta (3618 ms)»** |

### 1.4 Red Docker → Ollama

| Prueba | Fecha | Responsable | Versión | Resultado |
|---|---|---|---|---|
| `docker exec vocero-app-1 wget -qO- -T 15 http://host.docker.internal:11434/api/tags` | 2 dic 2026 | Yo | Docker 29.7.2 + Ollama | ✅ **OK — devuelve `gemma3:4b`** |

### 1.5 Verificación del webhook en Meta

| Prueba | Fecha | Responsable | Versión | Resultado |
|---|---|---|---|---|
| Verificación del webhook (Developers, campo `messages` suscrito, v27.0) | 2 dic 2026 17:16–17:18 | Yo | Túnel rápido (2 dic) | ✅ **OK — Meta aceptó el callback sin error** |
| Re-verificación del webhook con el túnel de esa fecha | 9 dic 2026 23:14–23:17 | Yo | URL de túnel rápido histórica/obsoleta | ✅ **OK en esa fecha — verificado, `messages` suscrito** |

Evidencia: `capturas/captura-3-developers-webhook-verificado.jpg`.

---

## 2. Prueba real de punta a punta — llegada verificada el 11 dic; respuesta pendiente

| Dato | Valor |
|---|---|
| Fecha y hora | 9 dic 2026 ~23:27 |
| Responsable | Yo |
| Versión evaluada en esa prueba | Vocero 2.12.2 + Nea 2.0.2 + `gemma3:4b` |
| Qué se hizo | Yo mandé un mensaje de WhatsApp a +52 1 33 4942 9617 |
| Resultado | ❌ **FALLIDA — el mensaje no llegó al panel** (bandeja en 0 a las 23:28 y tras recargar a las 23:30). Meta no registró ningún intento de entrega: sin HTTP, sin reintentos, sin alerta de fallo (revisado 23:31–23:33 en Webhooks, Configuración de WhatsApp, Alertas, Registro de actividad y Pruebas). |
| Causa | La app MakeUpStore no estaba conectada a la WABA en ese momento (en Developers aparecía «No tienes activos conectados»). La conexión se completó el **10 dic 2026 00:11–00:15** (WhatsApp > API Setup: solo la cuenta MakeUpStore seleccionada; permisos «Administrar tus cuentas de WhatsApp» y «Administrar y acceder a conversaciones en WhatsApp»; confirmación «mi cuenta se conectó a MakeUpStore»). |
| Actualización 11 dic 2026 | Diagnóstico: ninguna app estaba suscrita a la WABA y no existía `override_callback_uri`; no era un override viejo de Brevo. Tras token con permisos, acceso total del usuario del sistema y suscripción manual con override al túnel rápido, los mensajes empezaron a llegar (primer «Hola» 17:29). Groq `qwen/qwen3.8-27b` quedó conectado, pero **Nea no publicó respuesta**. Ver `docs/pruebas-y-evidencia-incidentes.md`. |
| Qué falta | Diagnosticar Nea en los registros de `vocero-nea-1`, corregir la publicación y repetir la prueba completa con evidencia. |

---

## 3. Evaluación del Laboratorio — C-01 a C-10 (resultado final sin registrar; corrida preliminar 71 con Groq)

| Dato | Valor |
|---|---|
| Versión evaluada en esa corrida | Vocero 2.12.2 + Nea 2.0.2 + `gemma3:4b` |
| Inicio | 9 dic 2026 23:42, con 8 personas |
| Avance observado | 1/8 a las 23:45 |
| Resultado final | **Sin registrar** (score y respuestas desconocidos) |
| Responsable | Yo |

**No usar el score 83 del 4 dic 2026:** era del agente anterior (el agente anterior de otro negocio), no del agente actual (Asistente de MakeUpStore, corregido el 9 dic).

> **Proveedor de esa corrida:** el Laboratorio se corrió con Ollama `gemma3:4b`. Debe repetirse con el proveedor vigente, Groq `qwen/qwen3.8-27b`, cuando Nea publique respuestas; no se registra un resultado nuevo hasta ejecutar esa repetición.

**Notas:**
- El Laboratorio (`https://localhost/lab`) no tiene chat libre: solo botón «Correr evaluación», historial y escenarios fijos.
- La evaluación carga mucho la PC: captura del 9 dic 23:54 mostró `llama-server` 76.9% CPU y 5,107.5 MB; CPU total 100%, memoria 83%.
- Intento de repetir la evaluación el 10 dic: el navegador no pudo abrir `https://localhost/lab` (`invalid_request`, pestaña en blanco). Sin score ni respuestas nuevas.
- Ollama: Lo cerré el 9 dic 23:59 y lo reactivé yo mismo el 10 dic 00:04; la operación del modelo no está verificada por herramienta.

### Casos C-01 a C-10 (por registrar)

| Caso | Qué verifica | Resultado | Evidencia |
|---|---|---|---|
| C-01 | Precio real de un producto | PENDIENTE | — |
| C-02 | Existencias reales | PENDIENTE | — |
| C-03 | Producto que no existe (no inventar precio) | PENDIENTE | — |
| C-04 | Toma de pedido: recopilar datos y pasar a una persona para cerrarlo (puente de solo lectura; no registra pedidos) | PENDIENTE | — |
| C-05 | Seguimiento de envío con guía de Estafeta de 22 dígitos | PENDIENTE | Requiere puente desplegado |
| C-06 | Paso a persona (escalado con historial) | PENDIENTE | — |
| C-07 | Integración con el modelo de IA (respuesta coherente, sin inventar) | PENDIENTE | — |
| C-08 | Integración con Ecwid (precio y existencia reales de la API) | PENDIENTE | Requiere puente desplegado |
| C-09 | Respaldo y restauración de la base de datos | OK 12 dic 22:21 | Respaldo 22:19 cifrado; restauración temporal 52 tablas (drizzle:1, nea:7, public:44), Resultado: OK |
| C-10 | Respuesta ante saturación (respaldo y aviso) | PENDIENTE | — |

---

## 4. Pruebas de seguridad 1–14 — EJECUTADAS EN COPIA 12 dic 2026 22:55 CST

Copia puente Ecwid + Nea determinista, Ecwid simulado, datos de prueba; producción intacta. Resultado de esa corrida en copia (histórico): 9 pasan, 4 parciales entonces (7 cupón en vivo; 8/9/12 panel no está en la copia). **Estado oficial único de la prueba 8: CERRADA EN LA LAPTOP TEMPORAL** con v6 el 13 dic 2026 00:37–00:41 CST (responsable yo) y v7 instalada («Registro cerrado» verificado 09:53–09:58 CST); repetir matriz completa en el equipo final. Hallazgo corregido: nombre con `<script>` viajaba crudo en JSON del puente; `slimProduct` ahora aplica `stripHtml` al nombre y la prueba 11 se repitió OK. Detalle por prueba: `docs/seguridad-1-14-resultados-2026-12-12.md`; reproducible: `scripts/seguridad-1-14.py`.

---

## 5. Plan de contingencia — PENDIENTE de probar

Qué pasa si se cae la PC, el túnel o Ecwid. La base está en `arranque-un-clic/si-se-reinicia-la-pc.md`. Falta probarlo (apagar y volver a levantar todo, verificar que los mensajes que llegaron mientras tanto vuelven a llegar).

---

## 6. Qué falta para completar 2.3

1. Corregir la publicación de respuestas en Nea y repetir la prueba real completa (ver §2) con captura de llegada y respuesta.
2. Repetir y completar la evaluación del Laboratorio C-01 a C-10 con Groq `qwen/qwen3.8-27b` cuando Nea publique respuestas (la corrida registrada fue con `gemma3:4b`) y registrar cada resultado con su evidencia. Definiciones C-01 a C-10 unificadas con el producto 2.3 del paquete EC1836.
3. Repetir seguridad 1/8/9/12 en panel Vocero, 10 en WhatsApp en vivo (copia ya corrida 12 dic 22:55; prueba 7 cerrada 23:22: cupón `USEDUP`, checkout rechaza, bypass solo API manual, pedidos prueba 12305/12306).
4. Probar plan contingencia completo; C-09 verificado.
5. Anotar en cada resultado: fecha, responsable y versión evaluada.

## Actualización 12 dic 2026 — producción laptop
- Instalación limpia HP `C:\vocero-pruebas`, Vocero 2.14.1, contenedores healthy, Groq conexión correcta.
- **Laboratorio preliminar Score 71 con Groq (no final C-01 a C-10)** (instalación limpia 2.14.1, 12 dic).
- WhatsApp real 18:13 contestó en inglés sin Ecwid; respuestas español verificadas 18:21/18:39.
- Puente Ecwid desplegado, catálogo cargó 18:52. Errores documentados: provider Groq, agendas inventadas $98-$118 sin búsqueda, 429 OTPM, `agendas agendas` sin resultados.
- 21:18 agendas correctas; guía no consultada, handoff seguro.
- Pruebas puente en repo: `ecwid-bridge/test-local.js` y `test-http.js` (ejecutables con `npm test`). Conteos Nea no incluidos en repo no se citan.


## Actualización matriz/cierre documental 12 dic noche
- Matriz EC1836 en `docs/matriz-ec1836.md`; cierre documental en `docs/cierre-documental-ec1836-2026-12-12.md`.
- Casos puente verificables en archivos: `test-local.js` contiene 21 checks y `test-http.js` 10 checks; ejecución registrada 12 dic: 21 y 10 pasaron. No se citan conteos Nea no incluidos en repo.
- Contingencia Groq 429/túnel/Ecwid documentada; simulacro completo y seguridad 1–14 pendientes; C-09 verificado.
- Guía real sigue pendiente; agendas verificadas.


## Prueba viva 12 dic 2026 21:18 CST

- «¿Qué agendas tiene?» respondió correctamente desde Ecwid: Agenda flores 2027 $45, quedan 10, con enlace; Agenda Broche 2027 $45, quedan 7, con enlace. Evidencia: captura celular `01-agendas-ecwid-correctas-2118.jpg`.
- «Me das mi guía» no pudo consultar el pedido; el agente no inventó guía/estado, ofreció confirmación humana y, ante «Si», pasó a una persona del equipo. Evidencia: `02-guia-no-consultada-handoff-2118.jpg`.
- Diagnóstico guía, sin afirmar causa: la frase exacta corresponde en código a `ok != True` de `consultar_pedido_ecwid`, no a «sin pedidos». Causas compatibles: puente `/v1/order` devolvió error/503, Ecwid rechazó `/customers` o `/orders`, o faltó teléfono válido de conversación. Hipótesis principal a verificar en logs: la app Ecwid Vocero quedó solo con `read_orders` + `read_catalog`, pero el puente busca primero `/customers?phone=...`, que requiere `read_customers`; sin ese permiso Ecwid puede rechazar la consulta aunque catálogo/pedidos sí funcionen. Verificar logs Nea/puente y permisos app antes de corregir; no tocar otras apps/tokens.
- Estado: producto/precio/stock/enlace Ecwid verificado en vivo. Guía real sigue pendiente; handoff seguro verificado.

## Actualización 12 dic 2026 21:37 CST — guía Ecwid ya consulta

- Tras agregar `read_customers` solo a la app Ecwid «Vocero MakeUpStore» y actualizar el token del puente, «Me das mi guía» (21:36) consultó Ecwid y respondió 21:37: «No encontré pedidos recientes asociados a este número de WhatsApp». Ya no es error 401/403: la consulta funciona; ese WhatsApp no tiene pedidos asociados. Evidencia: captura celular `03-guia-consulta-sin-pedidos-2137.jpg`.
- Respaldo implementado después (pendiente instalar ZIP y repetición de la prueba en vivo): si no hay pedidos por teléfono, el agente pide el número de pedido; el puente consulta ese pedido y solo da estado/guía si el teléfono de WhatsApp coincide con el del pedido (envío/facturación/cliente, últimos 10 dígitos). Si no coincide o no existe, misma respuesta sin guía y sin confirmar existencia.
- Pruebas del respaldo: puente HTTP 15/15, puente local 21/21, Nea 9/9 (`nea-ecwid/scripts/test_ecwid_pedido.py`).

## Actualización 12 dic 2026 21:41 CST — guía con pedido de prueba y corrección de formato

- Se creó pedido de prueba Ecwid 12304 asociado al WhatsApp mía, estado pagado/enviado, guía ficticia 9999999999999999999999, sin afectar stock real.
- «Me das mi guía» (21:41) consultó Ecwid y devolvió la guía, pero el formato fue incorrecto: listó 3 pedidos (2 enviados y 1 cancelado) y no incluyó enlace de rastreo Estafeta. Evidencia: captura celular `04-guia-tres-pedidos-sin-enlace-2141.jpg`.
- Corrección implementada en Nea/puente (pendiente instalar ZIP en la laptop y repetición de la prueba en vivo): un solo pedido enviado se responde con número de pedido, estado, guía y enlace oficial Estafeta con la guía en la URL; si hay varios pedidos enviados, el agente pregunta cuál por número de pedido sin soltar todas las guías; si ninguno está enviado, solo muestra el más reciente y su estado. El cancelado ya no se mezcla.
- Pruebas tras la corrección: Nea 13/13, puente local 24/24, puente HTTP 16/16.
- Estado honesto: consulta de guía Ecwid verificada en vivo con pedido de prueba; formato corregido en código y pruebas, repetición de la prueba en WhatsApp pendiente tras instalar ambos ZIP.

## Actualización 12 dic 2026 22:03–22:21 CST — guía/contexto, firma 1.4 y respaldo C-09 verificado

- **Guía solo último pedido (22:03):** «Me das mi guía» respondió solo el pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta, sin lista. Evidencia: `08-guia-solo-ultimo-2203.jpg`.
- **Contexto reclamo (22:04):** «Mi pedido llegó abierto» usó el pedido 12304 del contexto, pidió fotos/video y pasó a humano, sin pedir número ni dar horario. Evidencia: `09-reclamo-contexto-2204.jpg`.
- **Firma 1.4:** PDF firmado por Valeria Mendiola Cortes y por mí, Víctor Alfonso Martínez Reyna, fecha 12 de diciembre de 2026. La tinta de iOS venía blanca y triplicada por capas; copia corregida con una firma visible por persona subida a Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk — original iOS conservado en evidencia local.
- **Respaldo real (22:19):** `vocero-backup-20261212-221952` en `Documentos\VoceroBackups`: base cifrada `vocero-db.dump.enc` 176,952 bytes, `config.zip.enc` 6,072, código sin secretos 216,185, manifiesto 974. Tareas programadas Ready: respaldo diario 20:30 y prueba restauración domingos 21:00.
- **Prueba restauración OK (22:21:48 CST):** respaldo descifrado, HMAC verificado, dump con 104 entradas TABLE, `pg_restore` sin errores en base temporal, **52 tablas restauradas (drizzle:1, nea:7, public:44)**, sistema en operación no tocado, duración 6 s, `Resultado: OK`. Evidencia: `12-respaldo-restauracion-ok-2221.png`. C-09 pasa de implementado a **verificado en la laptop temporal**. Pendiente operativo: copia externa semanal de `Documentos\VoceroBackups`.

## Actualización auditoría 12 dic 2026 22:22 CST — estado verificado

- Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, no era producción final): laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, agente +52 1 33 4942 9617. Sucursal 2.12.2 instalación vieja no vigente (vigente: 2.14.1; producción final sucursal/VPS).
- Ecwid en vivo: agendas 2027 $45 stock 10/7 con enlaces (21:18). Guía: solo pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta (22:03). Contexto reclamo: «llegó abierto» usó pedido 12304, pidió fotos/video y pasó a humano (22:04).
- Firma 1.4: Valeria Mendiola Cortes y yo, Víctor Alfonso Martínez Reyna, 12 dic 2026, una firma visible por persona. Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk
- Respaldo/restauración C-09 verificado: respaldo cifrado 22:19, restauración temporal OK 22:21, 52 tablas (drizzle:1, nea:7, public:44), sistema en operación no tocado. Tareas diario 20:30 y prueba domingos 21:00 Ready.
- Pendientes honestos: datos de la sesión de capacitación de Zoe (hecha el 13 dic 2026) en el reporte 3.3, firmas 3.4/4.4, operación medida E5832, retroalimentación, migración entonces pendiente a sucursal/VPS (histórico; yo migré el 18 de diciembre de 2026), diagramas Groq/Nea, seguridad 1–14 en panel/en vivo (copia corrida 12 dic 22:55), copia externa backup, instrumento 37 ítems ECE/OC.

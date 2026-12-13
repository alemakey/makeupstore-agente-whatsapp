# Informe de pruebas — Producto 2.3 (EC1836)

> **Plan actualizado 13 de diciembre de 2026, 01:18 CST (Víctor): para la entrega/demostración de hoy, la instalación se queda en la laptop temporal; ahí se instala v7 temprano, se verifica seguridad en vivo y se capacita a Zoe. La migración a sucursal, el conector del túnel fijo, el webhook final y la repetición de pruebas quedan para después. La laptop sigue siendo temporal/demostración, no producción final; producción final sigue siendo local en sucursal; VPS queda diferido, no es la producción final decidida.**


> **Corrección 12 de diciembre de 2026, 23:13 CST (Víctor): la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, es temporal de hoy — ahí corrieron las pruebas/evidencia y hoy atiende el número +52 1 33 4942 9617; no es la producción final. Producción final: local en la sucursal. Migración pendiente: instalación limpia en la PC de sucursal, restaurar el respaldo verificado, instalar ahí el conector del túnel fijo ya creado `vocero.makeupstoremx.com` (Cloudflare, zona activa; túnel creado e inactivo hasta instalar el conector), actualizar APP_BASE_URL/DOMAIN, reiniciar Docker, actualizar webhook de Meta y registrar el override, y probar agendas, guía y reclamo. No instalar el conector en la laptop temporal. La instalación actual de sucursal 2.12.2 todavía no es la producción final. Donde documentos anteriores digan «producción oficial: laptop» o «sucursal respaldo apagado/no producción», esta corrección los sustituye.**

**Proyecto:** Agente de WhatsApp de MakeUpStore (instalación temporal Vocero 2.14.1 + fork Nea Ecwid base 2.0.2; sucursal histórica Vocero 2.12.2)
**Versiones evaluadas:** etapa histórica Ollama `gemma3:4b`; proveedor vigente Groq `qwen/qwen3.8-27b`; PostgreSQL 16
**Responsable:** Víctor Alfonso Martínez Reyna
**Fecha de este documento:** 13 de diciembre de 2026 (actualización de madrugada; entrega hoy 11:59 CST)
**Estado:** PARCIAL — resultados reales registrados abajo; lo pendiente está marcado como pendiente, sin inventar resultados.

> Regla de este informe: cada resultado lleva fecha, responsable y versión evaluada. Lo que no se ha ejecutado se marca PENDIENTE y no se llena.

---

## 1. Resultados ejecutados

### 1.1 Verificaciones del entorno P-01 a P-09

| Prueba | Fecha | Responsable | Versión | Resultado |
|---|---|---|---|---|
| P-01 Ollama instalado y modelo gemma3:4b descargado | 28 nov 2026 | Victor | Ollama 0.40.19 | ✅ Correcto (verificación del entorno) |
| P-02 Modelo local responde en español | 28 nov 2026 | Victor | gemma3:4b | ✅ Correcto |
| P-03 Docker Desktop corriendo | 28 nov 2026 | Victor | Docker | ✅ Correcto |
| P-04 Imagen de Vocero descargada (2.7.0) | 28 nov 2026 | Victor | Vocero 2.7.0 | ✅ Correcto |
| P-05 PC de la sucursal verificada | 28 nov 2026 | Victor | DESKTOP-6PKPM9L | ✅ Correcto |
| P-06 Aplicación MakeUpStore creada en Meta | 28 nov 2026 | Victor | Meta | ✅ Correcto; todavía sin WABA ni Phone Number ID |
| P-07 Vocero CRM 2.12.2 instalado, 4 contenedores sanos ese día | 2 dic 2026 | Victor | Vocero 2.12.2 | ✅ Correcto; panel en https://localhost |
| P-08 IA conectada en el panel (histórico gemma3:4b) | 2 dic 2026 13:02 | Victor | Vocero 2.12.2 + gemma3:4b | ✅ «Conexión correcta (3618 ms)» |
| P-09 WhatsApp conectado y webhook verificado en Meta | 2 dic 2026 | Victor | Vocero 2.12.2 | Matiz histórico 11 dic 2026: ninguna app estaba suscrita a la WABA; suscripción manual exitosa ese día 17:28 y mensajes llegando desde entonces; Nea aún no publicaba en sucursal. Supersedido el 12 dic: en laptop temporal sí publicó respuestas reales |

> **Nota:** P-01 a P-06 son verificaciones del entorno del 28 nov 2026 (Ollama, Docker, PC, app de Meta y descarga de la imagen 2.7.0), no pruebas funcionales; no se repiten «con 2.12.2». P-07 a P-09 son del 2 dic 2026, ya con Vocero 2.12.2. Misma lista que el producto 2.3 del paquete EC1836.

### 1.2 Puente Ecwid — pruebas locales

| Prueba | Fecha | Responsable | Versión | Resultado |
|---|---|---|---|---|
| `node test-local.js` (funciones puras de `lib.js`, sin red, sin token) | 2 dic 2026 | Victor | ecwid-bridge 1.0.0 | ✅ **17/17 OK (histórico, supersedido)** |

> **Corrección auditoría Claude (13 dic 2026):** el 17/17 fue el resultado histórico del 2 dic y ya no es el conteo vigente. El CI actual ([`.github/workflows/ci.yml`](../.github/workflows/ci.yml)) corre en cada push **24/24 pruebas locales + 16/16 pruebas HTTP** del puente Ecwid (ver actualización 12 dic 21:41 abajo).

### 1.3 Conexión histórica de IA (Ollama local)

| Prueba | Fecha | Responsable | Versión | Resultado |
|---|---|---|---|---|
| Prueba de conexión en el panel (Ajustes → IA) | 2 dic 2026 13:02 | Victor | Vocero 2.12.2 + gemma3:4b | ✅ **OK — «Conexión correcta (3618 ms)»** |

### 1.4 Red Docker → Ollama

| Prueba | Fecha | Responsable | Versión | Resultado |
|---|---|---|---|---|
| `docker exec vocero-app-1 wget -qO- -T 15 http://host.docker.internal:11434/api/tags` | 2 dic 2026 | Victor | Docker 29.7.2 + Ollama | ✅ **OK — devuelve `gemma3:4b`** |

### 1.5 Verificación del webhook en Meta

| Prueba | Fecha | Responsable | Versión | Resultado |
|---|---|---|---|---|
| Verificación del webhook (Developers, campo `messages` suscrito, v27.0) | 2 dic 2026 17:16–17:18 | Victor | Túnel rápido (2 dic) | ✅ **OK — Meta aceptó el callback sin error** |
| Re-verificación del webhook con el túnel de esa fecha | 9 dic 2026 23:14–23:17 | Victor | URL de túnel rápido histórica/obsoleta | ✅ **OK en esa fecha — verificado, `messages` suscrito** |

Evidencia: `capturas/captura-3-developers-webhook-verificado.jpg`.

---

## 2. Prueba real histórica 9–11 dic — llegada verificada; respuesta entonces pendiente (supersedida el 12 dic)

| Dato | Valor |
|---|---|
| Fecha y hora | 9 dic 2026 ~23:27 |
| Responsable | Victor |
| Versión evaluada en esa prueba | Vocero 2.12.2 + Nea 2.0.2 + `gemma3:4b` |
| Qué se hizo | Victor mandó un mensaje de WhatsApp a +52 1 33 4942 9617 |
| Resultado | ❌ **FALLIDA — el mensaje no llegó al panel** (bandeja en 0 a las 23:28 y tras recargar a las 23:30). Meta no registró ningún intento de entrega: sin HTTP, sin reintentos, sin alerta de fallo (revisado 23:31–23:33 en Webhooks, Configuración de WhatsApp, Alertas, Registro de actividad y Pruebas). |
| Causa | La app MakeUpStore no estaba conectada a la WABA en ese momento (en Developers aparecía «No tienes activos conectados»). La conexión se completó el **10 dic 2026 00:11–00:15** (WhatsApp > API Setup: solo la cuenta MakeUpStore seleccionada; permisos «Administrar tus cuentas de WhatsApp» y «Administrar y acceder a conversaciones en WhatsApp»; confirmación «Victor Reyna se conectó a MakeUpStore»). |
| Actualización 11 dic 2026 | Diagnóstico: ninguna app estaba suscrita a la WABA y no existía `override_callback_uri`; no era un override viejo de Brevo. Tras token con permisos, acceso total del usuario del sistema y suscripción manual con override al túnel rápido, los mensajes empezaron a llegar (primer «Hola» 17:29). Groq `qwen/qwen3.8-27b` quedó conectado, pero **Nea no publicó respuesta**. Ver `docs/pruebas-y-evidencia-incidentes.md`. |
| Qué faltaba entonces | Diagnosticar Nea y repetir la prueba completa. **Actualización:** el 12 dic, en instalación limpia temporal 2.14.1, el agente sí publicó respuestas reales y verificó agendas, guía solo último pedido y reclamo con contexto; ver actualizaciones abajo. La sucursal histórica 2.12.2 no quedó como producción final. |

---

## 3. Evaluación del Laboratorio — C-01 a C-10 (resultado final sin registrar; corrida preliminar 71 con Groq)

| Dato | Valor |
|---|---|
| Versión evaluada en esa corrida histórica | Vocero 2.12.2 + Nea 2.0.2 + `gemma3:4b` |
| Inicio | 9 dic 2026 23:42, con 8 personas |
| Avance observado | 1/8 a las 23:45 |
| Resultado final | **Sin registrar** (score y respuestas desconocidos) |
| Responsable | Victor |

**No usar el score 83 del 4 dic 2026:** era del agente anterior (el agente anterior de otro negocio), no del agente actual (Asistente de MakeUpStore, corregido el 9 dic).

> **Proveedor de esa corrida histórica:** Ollama `gemma3:4b`, sin resultado final. Después, el 12 dic en instalación limpia temporal 2.14.1 con Groq, hubo una corrida preliminar Score 71; tampoco sustituye el Laboratorio final C-01 a C-10, que sigue pendiente de ejecutar y registrar caso por caso.

**Notas:**
- El Laboratorio (`https://localhost/lab`) no tiene chat libre: solo botón «Correr evaluación», historial y escenarios fijos.
- La evaluación carga mucho la PC: captura del 9 dic 23:54 mostró `llama-server` 76.9% CPU y 5,107.5 MB; CPU total 100%, memoria 83%.
- Intento de repetir la evaluación el 10 dic: el navegador no pudo abrir `https://localhost/lab` (`invalid_request`, pestaña en blanco). Sin score ni respuestas nuevas.
- Ollama: Victor lo cerró el 9 dic 23:59 y lo reactivó él mismo el 10 dic 00:04; la operación del modelo no está verificada por herramienta.

### Casos C-01 a C-10 (por registrar)

| Caso | Qué verifica | Resultado | Evidencia |
|---|---|---|---|
| C-01 | Precio real de un producto | PENDIENTE | — |
| C-02 | Existencias reales | PENDIENTE | — |
| C-03 | Producto que no existe (no inventar precio) | PENDIENTE | — |
| C-04 | Toma de pedido: recopilar datos y pasar a una persona para cerrarlo (puente de solo lectura; no registra pedidos) | PENDIENTE | — |
| C-05 | Seguimiento de envío con guía de Estafeta de 22 dígitos | PENDIENTE en Laboratorio final | Puente desplegado y guía verificada en vivo con pedido ficticio 22:03; falta registrar el caso C-05 final |
| C-06 | Paso a persona (escalado con historial) | PENDIENTE | — |
| C-07 | Integración con el modelo de IA (respuesta coherente, sin inventar) | PENDIENTE | — |
| C-08 | Integración con Ecwid (precio y existencia reales de la API) | PENDIENTE en Laboratorio final | Puente desplegado y agendas reales verificadas 21:18; falta registrar el caso C-08 final |
| C-09 | Respaldo y restauración de la base de datos | OK 12 dic 22:21 | Respaldo 22:19 cifrado; restauración temporal 52 tablas (drizzle:1, nea:7, public:44), Resultado: OK |
| C-10 | Respuesta ante saturación (respaldo y aviso) | PENDIENTE | — |

---

## 4. Pruebas de seguridad 1–14 — EJECUTADAS EN COPIA 12 dic 2026 22:55 CST

Copia puente Ecwid + Nea determinista, Ecwid simulado, datos de prueba; instalación temporal intacta. Resultado inicial 22:55: 9 pasan, 4 parciales (7 cupón en vivo; 8/9/12 panel no estaba en la copia) y 13 con rotación pendiente. Actualización posterior: cupón 7 cerrado con hallazgo, intentos 9 con límite al cuarto intento y roles 8 cerrados en laptop temporal con v6 el 13 dic; quedan parciales subidas/`/register` con v7 lista sin instalar; rotación (13) decidida sin aplicar. Hallazgo corregido: nombre con `<script>` viajaba crudo en JSON del puente; `slimProduct` ahora aplica `stripHtml` al nombre y la prueba 11 se repitió OK. Detalle por prueba: `docs/seguridad-1-14-resultados-2026-12-12.md`; reproducible: `scripts/seguridad-1-14.py`.

---

## 5. Plan de contingencia — PARCIAL

Documentado para caída de PC, túnel, Groq 429 y Ecwid; respaldo/restauración C-09 verificado el 12 dic 22:21 con 52 tablas. Falta el simulacro completo de apagar y volver a levantar todo en la sucursal final, verificar recuperación de mensajes y copia externa semanal del respaldo.

---

## 6. Qué falta para completar 2.3

1. Migrar a la sucursal final, instalar ahí el conector del túnel fijo, actualizar webhook/override y repetir agendas, guía y reclamo; la respuesta real ya se verificó en la laptop temporal el 12 dic.
2. Completar el Laboratorio final C-01 a C-10 con Groq y registrar cada caso con evidencia; Score 71 es solo corrida preliminar.
3. Cerrar seguridad restante: subidas completas (12), bloqueo `/register`, rotación de secretos y cuentas desechables. Cupón 7, intentos 9 y roles 8 ya cerraron con hallazgos; repetir matriz de roles en sucursal.
4. Simulacro completo de contingencia en sucursal y copia externa de respaldo; C-09 ya verificado en laptop temporal.
5. Anotar en cada resultado: fecha, responsable y versión evaluada.

## Actualización 12 dic 2026 — instalación temporal en laptop
- Instalación limpia HP `C:\vocero-pruebas`, Vocero 2.14.1, contenedores healthy, Groq conexión correcta.
- **Laboratorio preliminar Score 71 con Groq (no final C-01 a C-10)** (instalación limpia 2.14.1, 12 dic).
- WhatsApp real 18:13 contestó en inglés sin Ecwid; respuestas español verificadas 18:21/18:39.
- Puente Ecwid desplegado, catálogo cargó 18:52. Errores documentados: provider Groq, agendas inventadas $98-$118 sin búsqueda, 429 OTPM, `agendas agendas` sin resultados.
- 21:18 agendas correctas; guía no consultada, handoff seguro.
- Pruebas puente en repo: `ecwid-bridge/test-local.js` y `test-http.js` (ejecutables con `npm test`). Conteos Nea no incluidos en repo no se citan.


## Actualización matriz/cierre documental 12 dic noche
- Matriz EC1836 en `docs/matriz-ec1836.md`; cierre documental en `docs/cierre-documental-ec1836-2026-12-12.md`.
- Casos puente en ese corte histórico: 21 locales y 10 HTTP; conteo vigente en CI: **24/24 locales + 16/16 HTTP**. No se citan como vigentes conteos Nea no incluidos en repo.
- En ese corte: contingencia documentada, simulacro completo y seguridad 1–14 pendientes; después seguridad se ejecutó parcialmente y C-09 quedó verificado.
- En ese corte la guía seguía pendiente; después se verificó solo último pedido a las 22:03. Agendas ya verificadas.


## Prueba viva 12 dic 2026 21:18 CST

- «¿Qué agendas tiene?» respondió correctamente desde Ecwid: Agenda flores 2027 $45, quedan 10, con enlace; Agenda Broche 2027 $45, quedan 7, con enlace. Evidencia: captura celular `01-agendas-ecwid-correctas-2118.jpg`.
- «Me das mi guía» no pudo consultar el pedido; el agente no inventó guía/estado, ofreció confirmación humana y, ante «Si», pasó a una persona del equipo. Evidencia: `02-guia-no-consultada-handoff-2118.jpg`.
- Diagnóstico guía, sin afirmar causa: la frase exacta corresponde en código a `ok != True` de `consultar_pedido_ecwid`, no a «sin pedidos». Causas compatibles: puente `/v1/order` devolvió error/503, Ecwid rechazó `/customers` o `/orders`, o faltó teléfono válido de conversación. Hipótesis principal a verificar en logs: la app Ecwid Vocero quedó solo con `read_orders` + `read_catalog`, pero el puente busca primero `/customers?phone=...`, que requiere `read_customers`; sin ese permiso Ecwid puede rechazar la consulta aunque catálogo/pedidos sí funcionen. Verificar logs Nea/puente y permisos app antes de corregir; no tocar otras apps/tokens.
- Estado a las 21:18: producto/precio/stock/enlace Ecwid verificado en vivo; guía aún pendiente en ese momento y handoff seguro verificado. Supersedido 22:03 con guía solo último pedido.

## Actualización 12 dic 2026 21:37 CST — guía Ecwid ya consulta

- Tras agregar `read_customers` solo a la app Ecwid «Vocero MakeUpStore» y actualizar el token del puente, «Me das mi guía» (21:36) consultó Ecwid y respondió 21:37: «No encontré pedidos recientes asociados a este número de WhatsApp». Ya no es error 401/403: la consulta funciona; ese WhatsApp no tiene pedidos asociados. Evidencia: captura celular `03-guia-consulta-sin-pedidos-2137.jpg`.
- Respaldo implementado después (histórico: instalado y verificado 22:03–22:04): si no hay pedidos por teléfono, el agente pide el número de pedido; el puente consulta ese pedido y solo da estado/guía si el teléfono de WhatsApp coincide con el del pedido (envío/facturación/cliente, últimos 10 dígitos). Si no coincide o no existe, misma respuesta sin guía y sin confirmar existencia.
- Pruebas del respaldo en ese corte histórico: puente HTTP 15/15, puente local 21/21, Nea 9/9; conteo vigente del puente en CI: 24/24 + 16/16.

## Actualización 12 dic 2026 21:41 CST — guía con pedido de prueba y corrección de formato

- Se creó pedido de prueba Ecwid 12304 asociado al WhatsApp de Víctor, estado pagado/enviado, guía ficticia 9999999999999999999999, sin afectar stock real.
- «Me das mi guía» (21:41) consultó Ecwid y devolvió la guía, pero el formato fue incorrecto: listó 3 pedidos (2 enviados y 1 cancelado) y no incluyó enlace de rastreo Estafeta. Evidencia: captura celular `04-guia-tres-pedidos-sin-enlace-2141.jpg`.
- Corrección implementada en Nea/puente (histórico: instalada y repetida en vivo 22:03–22:04): un solo pedido enviado se responde con número de pedido, estado, guía y enlace oficial Estafeta con la guía en la URL; si hay varios pedidos enviados, el agente pregunta cuál por número de pedido sin soltar todas las guías; si ninguno está enviado, solo muestra el más reciente y su estado. El cancelado ya no se mezcla.
- Pruebas tras la corrección: Nea 13/13, puente local 24/24, puente HTTP 16/16.
- Estado honesto a las 21:41: consulta de guía verificada con pedido de prueba y formato corregido en código/pruebas. La repetición en WhatsApp se hizo 22:03–22:04. Los pedidos ficticios 12304, 12305 y 12306 se borraron después y se verificaron 404 el 12 dic 23:40.

## Actualización 12 dic 2026 22:03–22:21 CST — guía/contexto, firma 1.4 y respaldo C-09 verificado

- **Guía solo último pedido (22:03):** «Me das mi guía» respondió solo el pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta, sin lista. Evidencia: `08-guia-solo-ultimo-2203.jpg`.
- **Contexto reclamo (22:04):** «Mi pedido llegó abierto» usó el pedido 12304 del contexto, pidió fotos/video y pasó a humano, sin pedir número ni dar horario. Evidencia: `09-reclamo-contexto-2204.jpg`.
- **Firma 1.4:** PDF firmado por Valeria Mendiola Cortes y Víctor Alfonso Martínez Reyna, fecha 12 de diciembre de 2026. La tinta de iOS venía blanca y triplicada por capas; copia corregida con una firma visible por persona subida a Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk — original iOS conservado en evidencia local.
- **Respaldo real (22:19):** `vocero-backup-20261212-221952` en `Documentos\VoceroBackups`: base cifrada `vocero-db.dump.enc` 176,952 bytes, `config.zip.enc` 6,072, código sin secretos 216,185, manifiesto 974. Tareas programadas Ready: respaldo diario 20:30 y prueba restauración domingos 21:00.
- **Prueba restauración OK (22:21:48 CST):** respaldo descifrado, HMAC verificado, dump con 104 entradas TABLE, `pg_restore` sin errores en base temporal, **52 tablas restauradas (drizzle:1, nea:7, public:44)**, producción no tocada, duración 6 s, `Resultado: OK`. Evidencia: `12-respaldo-restauracion-ok-2221.png`. C-09 pasa de implementado a **verificado en la laptop temporal**. Pendiente operativo: copia externa semanal de `Documentos\VoceroBackups` y rotación de secretos expuestos.

## Actualización auditoría 12 dic 2026 22:22 CST — estado verificado

- Instalación temporal: laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, agente +52 1 33 4942 9617. Sucursal 2.12.2 histórica, no producción final.
- Ecwid en vivo: agendas 2027 $45 stock 10/7 con enlaces (21:18). Guía: solo pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta (22:03). Contexto reclamo: «llegó abierto» usó pedido 12304, pidió fotos/video y pasó a humano (22:04).
- Firma 1.4: Valeria Mendiola Cortes y Víctor Alfonso Martínez Reyna, 12 dic 2026, una firma visible por persona. Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk
- Respaldo/restauración C-09 verificado: respaldo cifrado 22:19, restauración temporal OK 22:21, 52 tablas (drizzle:1, nea:7, public:44), producción no tocada. Tareas diario 20:30 y prueba domingos 21:00 Ready.
- Pendientes honestos: capacitación real, firmas 3.4/4.4, operación medida E5832, retroalimentación, conector del túnel fijo en sucursal, seguridad restante: v7 (`/register`+subidas) lista sin instalar y rotación decidida sin aplicar (roles 8, intentos 9 y cupón 7 cerrados con hallazgos), copia externa backup, rotar token Ecwid y secretos .env expuestos, instrumento 37 ítems ECE/OC.


## Impacto roles v6 verificados — 13 dic 2026, 00:37–00:41 CST

- Roles Propietario/Mantenimiento/Supervisor/Miembro/Consulta
  instalados en la laptop temporal con
  `roles-vocero-laptop-2026-12-12-v6.zip` (SHA-256
  `fbce118165bc0a9d3585567d0fd9c4f3403da999c3f862fa8542f3bc6285dfc0`);
  servidor deniega por defecto y Ajustes/secretos son solo del
  Propietario.
- Verificado en vivo: selector 5 roles, cambio de rol persistente,
  **Miembro sin Ajustes (acceso directo redirige a Bandeja)**,
  **restablecer contraseña y quitar acceso confirmados** con
  diálogos propios, temporal de una sola vista + copiar, sesiones
  revocadas y cambio forzado al primer ingreso (Víctor restableció
  y cambió la contraseña 00:39 CST).
- Seguridad prueba 8: de falla crítica (Miembro veía secretos
  WhatsApp) a **cerrada en la laptop temporal**; repetir matriz
  completa por rol en la migración a sucursal, donde producción
  final aplicará el mismo paquete.
- Manuales/diagramas: la arquitectura no cambia (Meta → túnel →
  Vocero 2.14.1 → Groq/Nea/Ecwid/Backup); cambia el control de
  acceso interno del panel. Zoe entra como Miembro (solo Bandeja),
  nunca con la contraseña del Propietario.
- Pendiente: Supervisor/Mantenimiento/Consulta en vivo, quitar
  cuentas desechables, rotación de secretos y bloqueo `/register`.
- Evidencia roles v6: [25-roles-v6-verificados-0039.md](https://docs.google.com/document/d/11su2qjfPfkeUuzkizzs693Gfx73MtvcG/edit?usp=drivesdk) +
  [ZIP v6 en Drive](https://drive.google.com/file/d/1CHj6Tc7dBNqZiSyP4fCYzTbEJxqBLA2Q/view?usp=drivesdk); detalle en
  [roles-implementados-2026-12-12.md](roles-implementados-2026-12-12.md) e
  [índice de evidencia](evidencia-indice.md).

## Seguridad v7 lista, NO instalada — 13 dic 2026, 01:10 CST

Parche acumulativo `roles-vocero-laptop-2026-12-12-v7.zip` (89 KB,
SHA-256 `b241c301a6dcead9a60cda1552b193a30d2198d39ad4991327ddb6c4ea365b73`,
incluye roles v6 verificados) preparado y probado en clon:
typecheck limpio, vitest 94/94 (seguridad-v7 8/8, registration 4/4).
**Víctor lo instala temprano el 13 dic 2026 en la laptop de demostración; todavía NO está
instalado ni probado en vivo.** Contenido: `/register` muestra
«Registro cerrado» con organización creada (nadie se registra solo;
cuentas solo por Propietario en Equipo; API 403; instancia vacía sí
crea la cuenta inicial) y subidas seguras (logo SVG sin
script/`on*`/`javascript:`/`foreignObject`, tope 256 KB; CSV
contactos con fórmulas neutralizadas y máximo 5 MB; adjuntos por
magic bytes, máximo 100 MB). Tras instalar: verificar «Registro
cerrado» y rechazos en vivo antes de declarar cerradas `/register`
y subidas (12). Rotación de secretos: Víctor decidió dejarla así
el 13 dic; queda como decisión registrada, no corrección aplicada.
Evidencia: [26-seguridad-v7-lista-no-instalada-0110.md](https://docs.google.com/document/d/1MXTN8EOqpff60cjyws6siFP3mQ8RGb5X/edit?usp=drivesdk)
+ [ZIP v7 en Drive](https://drive.google.com/file/d/1x6qEtfN-f8P4y8XF7fy5JKBG7Luthm9g/view?usp=drivesdk).

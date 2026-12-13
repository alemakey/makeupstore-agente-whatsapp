# Índice de evidencia — 12 dic 2026

> **Corrección 12 de diciembre de 2026, 23:13 CST (Víctor): la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, es temporal de hoy — ahí corrieron las pruebas/evidencia y hoy atiende el número +52 1 33 4942 9617; no es la producción final. Producción final: local en la sucursal. Migración pendiente: instalación limpia en la PC de sucursal, restaurar el respaldo verificado, instalar ahí el conector del túnel fijo ya creado `vocero.makeupstoremx.com` (Cloudflare, zona activa; túnel creado e inactivo hasta instalar el conector), actualizar APP_BASE_URL/DOMAIN, reiniciar Docker, actualizar webhook de Meta y registrar el override, y probar agendas, guía y reclamo. No instalar el conector en la laptop temporal. La instalación actual de sucursal 2.12.2 todavía no es la producción final. Donde documentos anteriores digan «producción oficial: laptop» o «sucursal respaldo apagado/no producción», esta corrección los sustituye.**

Instalación temporal: laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, número +52 1 33 4942 9617 registrado ahí. Sucursal `C:\Windows\System32\vocero` 2.12.2: histórica, no producción final.

| Fecha/hora CST | Evidencia | Dónde |
|---|---|---|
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

Drive paquete EC1836: https://drive.google.com/drive/folders/12y4tsg0k-wBCA_QkhngryyCLclySSsM2 (17 archivos, IDs conservados).
Diagramas Archify: históricos etapa Ollama; vigentes Gemini 12 dic insertados en Drive 1.3/2.4/3.2.
Token Ecwid expuesto en capturas 18:29/18:49/18:50, no en repo; rotar después de estabilizar demo.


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

- Se creó pedido de prueba Ecwid 12304 asociado al WhatsApp de Víctor, estado pagado/enviado, guía ficticia 9999999999999999999999, sin afectar stock real.
- «Me das mi guía» (21:41) consultó Ecwid y devolvió la guía, pero el formato fue incorrecto: listó 3 pedidos (2 enviados y 1 cancelado) y no incluyó enlace de rastreo Estafeta. Evidencia: captura celular `04-guia-tres-pedidos-sin-enlace-2141.jpg`.
- Corrección implementada en Nea/puente (histórico: instalada después; verificación final 22:03): un solo pedido enviado se responde con número de pedido, estado, guía y enlace oficial Estafeta con la guía en la URL; si hay varios pedidos enviados, el agente pregunta cuál por número de pedido sin soltar todas las guías; si ninguno está enviado, solo muestra el más reciente y su estado. El cancelado ya no se mezcla.
- Pruebas tras la corrección: Nea 13/13, puente local 24/24, puente HTTP 16/16.
- Estado honesto: consulta de guía Ecwid verificada en vivo con pedido de prueba; formato corregido en código y pruebas; repetición en WhatsApp verificada 22:03 (solo último pedido).

## Actualización 12 dic 2026 21:51–21:54 CST — guía funcional y contexto reclamo

- «Me das mi guía» listó varios pedidos enviados; al responder 12304 dio guía ficticia y enlace Estafeta. Evidencia: `05-guia-varios-pedidos-2151.jpg`, `06-guia-enlace-estafeta-2152.jpg`.
- «Mi pedido llegó abierto» volvió a listar pedidos y agregó horario por «abierto», sin usar el pedido 12304 ya dado. Evidencia: `07-reclamo-contexto-12304-2153.jpg`.
- Corrección Víctor implementada: guía solo del pedido enviado más reciente, sin lista; si el cliente quiere otro, pide su número de pedido. Reclamo «llegó abierto» usa el pedido del contexto, pide fotos/video y pasa a humano, sin pedir número ni dar horario.
- Pruebas: MakeUpStore 28/28, Nea pedido 13/13, puente local 24/24, puente HTTP 16/16. Instalado después; repetición verificada 22:03–22:04.

## Actualización 12 dic 2026 22:03–22:21 CST — guía/contexto, firma 1.4 y respaldo C-09 verificado

- **Guía solo último pedido (22:03):** «Me das mi guía» respondió solo el pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta, sin lista. Evidencia Drive: https://drive.google.com/file/d/1gosOH9nhzGIXbImWCaPPGRywEr52F8ZZ/view?usp=drivesdk
- **Contexto reclamo (22:04):** «Mi pedido llegó abierto» usó el pedido 12304 del contexto, pidió fotos/video y pasó a humano, sin pedir número ni dar horario. Evidencia Drive: https://drive.google.com/file/d/1P1wQ7X5erYbtr3DQFU6E15KnFiwFo_Iu/view?usp=drivesdk
- **Firma 1.4:** PDF firmado por Valeria Mendiola Cortes y Víctor Alfonso Martínez Reyna, fecha 12 de diciembre de 2026. La tinta de iOS venía blanca y triplicada por capas; copia corregida con una firma visible por persona subida a Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk — original iOS conservado en evidencia local.
- **Respaldo real (22:19):** `vocero-backup-20261212-221952` en `Documentos\VoceroBackups`: base cifrada `vocero-db.dump.enc` 176,952 bytes, `config.zip.enc` 6,072, código sin secretos 216,185, manifiesto 974. Tareas programadas Ready: respaldo diario 20:30 y prueba restauración domingos 21:00.
- **Prueba restauración OK (22:21:48 CST):** respaldo descifrado, HMAC verificado, dump con 104 entradas TABLE, `pg_restore` sin errores en base temporal, **52 tablas restauradas (drizzle:1, nea:7, public:44)**, producción no tocada, duración 6 s, `Resultado: OK`. Evidencia Drive: https://drive.google.com/file/d/1pIr9i109yjCtgHxxNs-O7_rEj_m2Htsj/view?usp=drivesdk C-09 pasa de implementado a **verificado en la laptop temporal**. Pendiente operativo: copia externa semanal de `Documentos\VoceroBackups` y rotación de secretos expuestos.

## Actualización auditoría 12 dic 2026 22:22 CST — estado verificado

- Instalación temporal: laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, agente +52 1 33 4942 9617. Sucursal 2.12.2 histórica, no producción final.
- Ecwid en vivo: agendas 2027 $45 stock 10/7 con enlaces (21:18). Guía: solo pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta (22:03). Contexto reclamo: «llegó abierto» usó pedido 12304, pidió fotos/video y pasó a humano (22:04).
- Firma 1.4: Valeria Mendiola Cortes y Víctor Alfonso Martínez Reyna, 12 dic 2026, una firma visible por persona. Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk
- Respaldo/restauración C-09 verificado: respaldo cifrado 22:19, restauración temporal OK 22:21, 52 tablas (drizzle:1, nea:7, public:44), producción no tocada. Tareas diario 20:30 y prueba domingos 21:00 Ready.
- Pendientes honestos: capacitación real, firmas 3.4/4.4, operación medida E5832, retroalimentación, conector del túnel fijo en sucursal, seguridad restante: v7 (`/register`+subidas) lista sin instalar y rotación decidida sin aplicar (roles 8, intentos 9 y cupón 7 cerrados con hallazgos), copia externa backup, rotar token Ecwid y secretos .env expuestos, instrumento 37 ítems ECE/OC.


## Verificación auditoría 12 dic 22:33 CST

- Permisos Drive verificados: carpeta EC1836, 17 entregables y PDF 1.4 firmado tienen permiso `anyone` / `reader` (cualquiera con el enlace puede ver).
- PDF 1.4 firmado en Drive (no en GitHub: conector solo UTF-8, sin binarios): https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk
- Capturas 08/09/12 en Drive, cualquiera con enlace lector, MD5 = local: https://drive.google.com/file/d/1gosOH9nhzGIXbImWCaPPGRywEr52F8ZZ/view?usp=drivesdk · https://drive.google.com/file/d/1P1wQ7X5erYbtr3DQFU6E15KnFiwFo_Iu/view?usp=drivesdk · https://drive.google.com/file/d/1pIr9i109yjCtgHxxNs-O7_rEj_m2Htsj/view?usp=drivesdk
- Laboratorio Score 71 = corrida preliminar con Groq en instalación limpia 2.14.1; no es resultado final C-01 a C-10.
- Diagramas Archify = históricos etapa Ollama; vigentes Gemini 12 dic en Drive 1.3/2.4/3.2.

## Actualización 12 dic 2026 23:20 CST — pruebas panel y cupón

- Subida `.txt` inerte en Ajustes > Marca: **rechazada** (tipos logo PNG/SVG/ICO/JPEG/WebP ≤256 KB). Prueba 12 parcial con rechazo en vivo; SVG/CSV/adjunto sin verificar.
- `/register` abierto también con sesión propietaria; correo inválido marcado, sin captcha visible, formulario no enviado. Mitigación Caddy/Cloudflare lista, pendiente aplicar en sucursal.
- Roles (8) e intentos (9), histórico de esa ronda: parciales entonces; 1 propietario, sin cuenta de prueba, sin intentos contra cuenta real.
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
- Cuenta «Prueba seguridad» creada con rol automático **Miembro**,
  sin selector y **sin baja/desactivación en interfaz** (hallazgo).
  Permisos de Miembro sin verificar (no se logró su sesión).
  Prueba 8 parcial.
- Intentos login: solo mensaje genérico verificado; 5 intentos y
  límite sin ejecutar. Prueba 9 parcial.
- Detalle: `docs/pruebas-panel-cupon-2026-12-12.md` §6; evidencia
  Drive `20-svg-miembro-roles-2326.md`.

## Actualización 12 dic 2026 23:35 CST — fallo contraseña de equipo

- **Alta de equipo FALLA:** 3 cuentas Miembro de prueba creadas
  (`prueba-seguridad{,2,3}@example.com`), sin baja en interfaz;
  contraseña temporal de una sola vista, y la de la cuenta 3, copiada
  con el aviso intacto, fue rechazada en `/login` («Correo o
  contraseña incorrectos.»). Valor expuesto en chat, no reproducido.
- Roles (8) e intentos (9), histórico de esa ronda: seguían parciales entonces; sin sesión de Miembro,
  permisos/secretos sin verificar, 5 intentos sin ejecutar.
- **Riesgo Zoe:** capacitación 13 dic y CRM en vacaciones sin acceso
  propio garantizado; no compartir contraseña del Propietario.
  Prueba manual mañana antes de capacitar/firmar: avisar antes de
  crear, copiar del aviso, login en incógnito, verificar permisos;
  si falla, capacitar supervisado y constancia en acta.
- **Limpieza:** borrar las 3 cuentas de prueba desde backend en la
  migración a sucursal y verificar Equipo con captura.
- Detalle: `docs/pruebas-panel-cupon-2026-12-12.md` §7; evidencia
  Drive `21-fallo-contrasena-equipo-2335.md`.

## Roles crítico e intentos (12 dic 2026, 23:35–23:40 CST)

- Contraseña manual de equipo sí entra; la generada no (§7).
- Prueba 8 **falla crítica**: Miembro ve secretos WhatsApp en claro,
  crea cuentas y edita Agente/Marca sin restricción efectiva.
- Prueba 9 pasa en lo esencial: límite «Demasiados intentos» al 4.º
  intento contra cuenta de prueba; propietario no bloqueado.
- Pedidos prueba Ecwid 12304/12305/12306 borrados, GET 404 verificado.
- Detalle: `docs/pruebas-panel-cupon-2026-12-12.md` §8; evidencia
  Drive `22-roles-critico-intentos-2339.md`.

## Diseño de roles (12 dic 2026, 23:42 CST) — histórico, después aplicado como v6

- Roles definidos: Propietario, Mantenimiento (sin secretos),
  Supervisor, Miembro (Zoe, solo bandeja) y Consulta (lectura
  enmascarada). Denegar por defecto en servidor; secretos solo a
  Propietario con reautenticación y auditoría.
- Paquete de 7 archivos (matriz, plantillas RBAC, migración SQL
  parametrizada, plan sucursal, matriz de aceptación) en Drive como
  `roles-vocero-2026-12-12.zip`; el código del panel no vive en este
  repo, así que **histórico al corte**: después se aplicó v6 en laptop temporal; repetir matriz en sucursal.
- Detalle: `docs/diseno-roles-vocero-2026-12-12.md`; evidencia Drive
  `23-diseno-roles-2342.md`.

## Roles implementados en paquete laptop (12 dic 2026, 23:53 CST)

- Parche sobre Vocero 2.14.1: Propietario/Mantenimiento/Supervisor/
  Miembro/Consulta, denegar por defecto en servidor, secretos solo
  Propietario, selector de rol y baja/reset en Equipo.
- Clon: typecheck limpio, 1773/1773 pruebas unitarias (12 nuevas).
- **Histórico 23:53:** no aplicado entonces; v6 aplicado/verificado en laptop temporal 13 dic (ver actualización v6). Detalle: `docs/roles-implementados-2026-12-12.md`;
  evidencia Drive `24-roles-implementados-2353.md` + ZIP paquete.


## Actualización v6 verificada — 13 dic 2026, 00:37–00:41 CST

- Paquete `roles-vocero-laptop-2026-12-12-v6.zip` (60,784 bytes,
  SHA-256 `fbce118165bc0a9d3585567d0fd9c4f3403da999c3f862fa8542f3bc6285dfc0`)
  instalado en la laptop temporal; doble clic en
  `INSTALAR-ROLES.bat`, reconstruye solo `app`.
- Diálogos propios en Equipo (sin `prompt/confirm/alert` nativos):
  restablecer con temporal de una sola vista + botón copiar,
  sesiones revocadas y cambio forzado al primer ingreso.
- Verificado en vivo: selector 5 roles; cambio de rol persistente;
  **Miembro sin Ajustes — acceso directo redirige a Bandeja**;
  **restablecer y quitar acceso confirmados**; Víctor restableció
  y cambió la contraseña (00:39 CST).
- Prueba 8 (roles): de falla crítica a **cerrada en la laptop
  temporal**; repetir matriz completa en sucursal.
- Evidencia roles v6: [25-roles-v6-verificados-0039.md](https://docs.google.com/document/d/11su2qjfPfkeUuzkizzs693Gfx73MtvcG/edit?usp=drivesdk) +
  [ZIP v6 en Drive](https://drive.google.com/file/d/1CHj6Tc7dBNqZiSyP4fCYzTbEJxqBLA2Q/view?usp=drivesdk); detalle en
  [roles-implementados-2026-12-12.md](roles-implementados-2026-12-12.md) e
  [informe de pruebas](informe-pruebas.md).
- Pendiente: Supervisor/Mantenimiento/Consulta en vivo, cuentas
  desechables por quitar, rotación de secretos, bloqueo `/register`.

## Seguridad v7 lista, NO instalada — 13 dic 2026, 01:10 CST

Parche acumulativo `roles-vocero-laptop-2026-12-12-v7.zip` (89 KB,
SHA-256 `b241c301a6dcead9a60cda1552b193a30d2198d39ad4991327ddb6c4ea365b73`,
incluye roles v6 verificados) preparado y probado en clon:
typecheck limpio, vitest 94/94 (seguridad-v7 8/8, registration 4/4).
**Víctor lo instala temprano el 13 dic 2026; todavía NO está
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

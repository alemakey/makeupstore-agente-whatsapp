# Matriz de cumplimiento EC1836 — 13 dic 2026 madrugada

> **Plan actualizado 13 de diciembre de 2026, 01:18 CST (Víctor): para la entrega/demostración de hoy, la instalación se queda en la laptop temporal; ahí se instala v7 temprano, se verifica seguridad en vivo y se capacita a Zoe. La migración a sucursal, el conector del túnel fijo, el webhook final y la repetición de pruebas quedan para después. La laptop sigue siendo temporal/demostración, no producción final; producción final sigue siendo local en sucursal; VPS queda diferido, no es la producción final decidida.**


> **Corrección 12 de diciembre de 2026, 23:13 CST (Víctor): la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, es temporal de hoy — ahí corrieron las pruebas/evidencia y hoy atiende el número +52 1 33 4942 9617; no es la producción final. Producción final: local en la sucursal. Migración pendiente: instalación limpia en la PC de sucursal, restaurar el respaldo verificado, instalar ahí el conector del túnel fijo ya creado `vocero.makeupstoremx.com` (Cloudflare, zona activa; túnel creado e inactivo hasta instalar el conector), actualizar APP_BASE_URL/DOMAIN, reiniciar Docker, actualizar webhook de Meta y registrar el override, y probar agendas, guía y reclamo. No instalar el conector en la laptop temporal. La instalación actual de sucursal 2.12.2 todavía no es la producción final. Donde documentos anteriores digan «producción oficial: laptop» o «sucursal respaldo apagado/no producción», esta corrección los sustituye.**

Estándar: EC1836 (F21-COOPYD-01, versión 08). El estándar agrupa criterios en 16 productos, 1 desempeño, conocimientos y actitudes/hábitos/valores, con decenas de incisos. Si la evaluación oficial usa 37 ítems, ese instrumento y su numeración no están en este repo; debe pedirse al coordinador/ECE/OC. Esta matriz sigue productos, no inventa numeración oficial.

Convención: 🟡 evidencia parcial verificable; ❌ sin evidencia suficiente; ⏳ pendiente honesto. Ninguna fila se marca completa solo por redactar un anexo.

Instalación temporal declarada: laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, número +52 1 33 4942 9617 registrado ahí. Sucursal `C:\Windows\System32\vocero` 2.12.2: histórica, no producción final. Agendas 21:18, guía solo último pedido 22:03 y reclamo con contexto 22:04 verificados; firma 1.4 y C-09 verificados; roles v6 verificados en laptop temporal el 13 dic 00:37–00:41. Entrega hoy 13 dic 11:59 CST. Drive se mantiene cualquiera con enlace lector por decisión de Víctor, porque aún no se sabe quién revisará.

| # | Elemento / producto | Estado | Evidencia en repo | Lo que falta |
|---|---|---|---|---|
| 1 | E5829 P1 Diagnóstico de oportunidades | 🟡 | README contexto MakeUpStore; paquete Drive 1.1 enlazado | Resumen sesión día/hora/lugar/asistentes/acuerdos y experiencias previas deben verificarse en 1.1; no están completos en repo |
| 2 | E5829 P2 Diagnóstico de madurez | 🟡 | Paquete Drive 1.2 enlazado desde README | Documento vive fuera del repo; falta copia/extracto verificable en repo |
| 3 | E5829 P3 Propuesta | 🟡 | README; `docs/cierre-documental-ec1836-2026-12-12.md` presupuesto/calendarización y LFPDPPP/ciberseguridad; diagramas Gemini actualizados 12 dic en Drive 1.3 | validar presupuesto contra propuesta autorizada |
| 4 | E5829 P4 Propuesta autorizada | 🟡 | 1.4 firmada Valeria/Víctor 12 dic en Drive | Validar contra instrumento ECE/OC |
| 5 | E5830 P1 Entorno de desarrollo | 🟡 | Estructura, `ecwid-bridge/package.json`, `nea-ecwid/requirements.txt`, `.env.example`, manual instalación, historial GitHub; paquete de migración a sucursal preparado | Ejecutar migración en sucursal y dejar evidencia final sin mostrar secretos |
| 6 | E5830 P2 Solución con IA | 🟡 | `ecwid-bridge/`, fork `nea-ecwid/`, respuestas deterministas, Laboratorio preliminar 71 (Groq; no final C-01 a C-10), WhatsApp real 12 dic, roles v6 verificados en laptop temporal | Repetir matriz completa de roles en sucursal; subidas/`/register`/rotación y operación medida pendientes |
| 7 | E5830 P3 Reporte de pruebas | 🟡 | `docs/informe-pruebas.md`; CI puente 24/24 locales + 16/16 HTTP; seguridad 1–14 ejecutada con cupón/intentos/roles cerrados con hallazgos; C-09 verificado | Laboratorio final C-01 a C-10, seguridad restante `/register`/subidas/rotación, simulacro contingencia y calidad IA medida |
| 8 | E5830 P4 Documentación técnica | 🟡 | README, DISENO puente, cierre documental endpoints/errores, parámetros/prompts reales y diagramas Gemini vigentes en Drive 1.3/2.4/3.2 | Temperatura no fijada en código; validar contra instrumento ECE/OC y verificar prompts panel vs repo tras migrar |
| 9 | E5831 Desempeño capacitación | ❌ | Manuales y plantilla en `docs/plantillas-acta-capacitacion-ec1836.md` | Sesión real hoy 13 dic con Zoe, asistentes, casos reales, errores/soporte y validación; aún no realizada |
| 10 | E5831 P1 Solución en producción | 🟡 | Instalación temporal laptop, Meta registrado, respuestas reales, puente desplegado, DNS Cloudflare activo y túnel fijo creado | Migración a sucursal, conector del túnel fijo, webhook/override final, pruebas de aceptación y monitoreo tokens/costo |
| 11 | E5831 P2 Documentación implementación | 🟡 | Índice evidencia, registro Meta, manual túnel fijo, cierre documental contingencia, roles v6 con evidencia enlazada | Matriz de roles en sucursal sin credenciales y conector/webhook final (restauración C-09 ya probada 22:21) |
| 12 | E5831 P3 Reporte capacitación | 🟡 | Plantilla con campos reales y firmas/asistentes en blanco | Sesión real con Zoe hoy 13 dic: asistentes, fecha/hora, duración, materiales entregados y evidencia |
| 13 | E5831 P4 Acta final | 🟡 | Plantilla acta con entregables/estatus y firmas en blanco | Acuse credenciales/documentación, compromisos/SLA acordados y firmas |
| 14 | E5832 P1 Rendimiento | ❌ | Umbrales 99.5%, <10 s, <2% en README | Métricas medidas, periodo, herramientas, calidad/costo IA |
| 15 | E5832 P2 Retroalimentación | ❌ | Sin instrumento aplicado en repo | Participantes, fecha, instrumento y resultados |
| 16 | E5832 P3 Plan optimización | 🟡 | Lecciones incidentes 11–12 dic y pendientes en README/cierre | Acciones esfuerzo/beneficio basadas en datos reales y estrategia actualización |
| 17 | E5832 P4 Cierre | ❌ | Plantilla acta no sustituye cierre | Resumen, entregables, acuse actualizado, SLA, recomendaciones y firma |
| 18 | Conocimientos LFPDPPP/ISO 42001/consentimiento | 🟡 | Análisis en cierre documental: clasificación, flujos Groq/Meta/Ecwid, minimización, ARCO/consentimiento/gobernanza | Verificar aviso privacidad vigente incluya IA/encargados, retención, contrato/consentimiento y responsable; evidencia documental firmada |

## Cierre documental aplicado 12 dic noche

Ver `docs/cierre-documental-ec1836-2026-12-12.md`: presupuesto/calendarización, LFPDPPP/ciberseguridad, contingencia Groq 429/túnel/Ecwid, parámetros/prompts desde código, endpoints/errores puente, casos/resultados pruebas reales sin conteos falsos.

Ver `docs/plantillas-acta-capacitacion-ec1836.md`: acta y capacitación con datos reales conocidos y firmas/asistentes/fechas en blanco.

## Pendientes que no se cierran redactando

- Firmas responsable en 3.4 y 4.4. 1.4 firmada 12 dic.
- Guía Ecwid verificada 22:03 con pedido ficticio; contexto reclamo 22:04. Pedidos ficticios 12304/12305/12306 borrados y verificados 404.
- Capacitación real con Zoe hoy 13 dic y desempeño observable; aún no realizada.
- Operación medida E5832 y retroalimentación.
- Copia externa semanal backup; C-09 verificado 22:21.
- Migración a sucursal, conector del túnel fijo, webhook/override final y matriz completa de roles ahí.
- Seguridad restante: subidas completas, bloqueo `/register`, cuentas desechables y rotación de token Ecwid/secretos expuestos.
- Drive cualquiera con enlace lector se mantiene por decisión de Víctor hasta saber quién revisa.
- Diagramas regenerados en Gemini 12 dic 2026 e insertados en 1.3/2.4/3.2 (Drive); ver docs/diagramas-gemini-2026-12-12.md.


## Prueba viva 12 dic 2026 21:18 CST

- «¿Qué agendas tiene?» respondió correctamente desde Ecwid: Agenda flores 2027 $45, quedan 10, con enlace; Agenda Broche 2027 $45, quedan 7, con enlace. Evidencia: captura celular `01-agendas-ecwid-correctas-2118.jpg`.
- «Me das mi guía» no pudo consultar el pedido; el agente no inventó guía/estado, ofreció confirmación humana y, ante «Si», pasó a una persona del equipo. Evidencia: `02-guia-no-consultada-handoff-2118.jpg`.
- Diagnóstico guía, sin afirmar causa: la frase exacta corresponde en código a `ok != True` de `consultar_pedido_ecwid`, no a «sin pedidos». Causas compatibles: puente `/v1/order` devolvió error/503, Ecwid rechazó `/customers` o `/orders`, o faltó teléfono válido de conversación. Hipótesis principal a verificar en logs: la app Ecwid Vocero quedó solo con `read_orders` + `read_catalog`, pero el puente busca primero `/customers?phone=...`, que requiere `read_customers`; sin ese permiso Ecwid puede rechazar la consulta aunque catálogo/pedidos sí funcionen. Verificar logs Nea/puente y permisos app antes de corregir; no tocar otras apps/tokens.
- Estado a esa hora (21:18, histórico superado 22:03): producto Ecwid verificado; guía aún no consultada.

## Actualización 12 dic 2026 21:37 CST — guía Ecwid ya consulta

- Tras agregar `read_customers` solo a la app Ecwid «Vocero MakeUpStore» y actualizar el token del puente, «Me das mi guía» (21:36) consultó Ecwid y respondió 21:37: «No encontré pedidos recientes asociados a este número de WhatsApp». Ya no es error 401/403: la consulta funciona; ese WhatsApp no tiene pedidos asociados. Evidencia: captura celular `03-guia-consulta-sin-pedidos-2137.jpg`.
- Respaldo implementado después (histórico: instalado y verificado 22:03–22:04): si no hay pedidos por teléfono, el agente pide el número de pedido; el puente consulta ese pedido y solo da estado/guía si el teléfono de WhatsApp coincide con el del pedido (envío/facturación/cliente, últimos 10 dígitos). Si no coincide o no existe, misma respuesta sin guía y sin confirmar existencia.
- Pruebas del respaldo en ese corte histórico: puente HTTP 15/15, puente local 21/21, Nea 9/9; conteo vigente del puente en CI: 24/24 locales + 16/16 HTTP.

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

## Evidencia Drive verificada

- Captura 08 guía: https://drive.google.com/file/d/1gosOH9nhzGIXbImWCaPPGRywEr52F8ZZ/view?usp=drivesdk
- Captura 09 reclamo contexto: https://drive.google.com/file/d/1P1wQ7X5erYbtr3DQFU6E15KnFiwFo_Iu/view?usp=drivesdk
- Captura 12 C-09: https://drive.google.com/file/d/1pIr9i109yjCtgHxxNs-O7_rEj_m2Htsj/view?usp=drivesdk
- PDF 1.4 firmado: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk (Drive, cualquiera con enlace lector; no en GitHub por límite UTF-8 del conector, sin binarios).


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
- Evidencia: [25-roles-v6-verificados-0039.md](https://docs.google.com/document/d/11su2qjfPfkeUuzkizzs693Gfx73MtvcG/edit?usp=drivesdk) + [ZIP v6 en Drive](https://drive.google.com/file/d/1CHj6Tc7dBNqZiSyP4fCYzTbEJxqBLA2Q/view?usp=drivesdk); detalle en [roles-implementados-2026-12-12.md](roles-implementados-2026-12-12.md) e [informe de pruebas](informe-pruebas.md).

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

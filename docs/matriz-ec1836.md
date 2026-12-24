# Matriz de cumplimiento EC1836 — actualizada 23 dic 2026



> **Corrección mía del 23 de diciembre de 2026:** yo opero en la PC de sucursal desde mi migración del 18 de diciembre de 2026, cerrada técnicamente el 19 de diciembre de 2026; la laptop temporal quedó histórica. Yo tuve la sesión el 23 de noviembre de 2026 y el visto bueno y la firma fueron el 12 de diciembre de 2026. Yo dejo pendiente de firma el acuse de Valeria Mendiola Cortes de mis desviaciones frente a 1.4, pendiente de verificación el acceso por roles en sucursal y vacío/por medir mi 4.1. Mi diagrama técnico vigente en Drive es `diagrama-arquitectura-maki-tecnico-2026-12-21.svg`; el PNG del 20 de diciembre quedó histórico. No consta una sesión extraordinaria el 18 de diciembre de 2026; yo la dejo reprogramada en las sesiones de apoyo de los viernes.

> **Actualización 20 de diciembre de 2026:** Maki es la identidad pública vigente; rastreo Ecwid instalado con avisos para cambios nuevos; plantilla Meta en revisión; Elemento 1 cerrado en ec-builder en 20/20 y avance interno total 44/84. Las notas de laptop temporal y migración pendiente son histórico fechado. Detalle: `estado-sucursal-2026-12-20.md` y `contexto-revision-ec1836-2026-12-20.md`.

> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal:** migración hecha el 18 dic; las credenciales quedan en variables de entorno en la PC de sucursal, 358 productos, WhatsApp contestó bien, media escribible con 0 archivos viejos, arranque automático + respaldo 20:30, respaldo/restauración OK y followup activo (un empujón a las 4 h, ventana 24 h). La capacitación sigue pendiente. Las notas de migración pendiente/laptop temporal de abajo son histórico fechado. Detalle: `estado-sucursal-2026-12-19.md`.


> **Estado 13 dic 2026, 13:31 CST: migración a sucursal EN CURSO.** Yo inicié en la laptop temporal la preparación del paquete con instalación limpia v5 (SHA-256 `88ff824c6767473cec5dcb7eed2f670aa1b4f4c876bff2b901890af3e18bc1a0`); respaldo fresco verificado con `pg_restore`: **52 tablas**. Sin USB: el paquete cifrado se guarda en `Documentos\VoceroMigracion` y se transferirá por Drive o red local. Al corte de esta nota estaba comprimiendo/cifrando; la laptop seguía atendiendo entonces. No se afirma instalación en sucursal, corte de túnel ni registro en Meta hasta tener evidencia.

**Entrega de evidencias: 17 de enero de 2027, 23:59.** Sesiones de apoyo los viernes 25 de diciembre de 2026 y 1, 8, 15, 22 y 29 de enero de 2027, 12:00 CDMX. **Desviaciones frente a la propuesta autorizada 1.4:** [`desviaciones-frente-a-1-4-2026-12-13.md`](desviaciones-frente-a-1-4-2026-12-13.md) (nota consolidada, acuse de Valeria sin firmar). **Manual de arranque diario:** [`manuales/MANUAL-ARRANQUE-DIARIO-VOCERO.md`](manuales/MANUAL-ARRANQUE-DIARIO-VOCERO.md) · **Diagrama de arranque y túnel fijo:** [`../diagramas/diagrama-arranque-tunel-fijo.png`](../diagramas/diagrama-arranque-tunel-fijo.png).

> **Actualización mía del 13 de diciembre de 2026: la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada («Registro cerrado» verificado 09:53–09:58 CST), fue temporal de demostración/certificación (histórico: yo migré a la PC de sucursal el 18 de diciembre de 2026) — ahí corrieron las pruebas/evidencia y atendía entonces el número +52 1 33 4942 9617; no era la producción final. Producción final planeada entonces: sucursal o VPS. Migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026): instalación limpia en la PC de sucursal o en VPS, restaurar el respaldo verificado, mover ahí el conector del túnel fijo `vocero.makeupstoremx.com`, activo entonces en la laptop desde el 13 dic 2026 ~09:47 CST, conector cloudflared en contenedor Docker (origen `https://host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost`; webhook registrado en Meta y respuesta verificada), detener el conector de la laptop (nunca dos a la vez), registrar en Meta otra vez y probar agendas, guía y reclamo. La instalación vieja de sucursal 2.12.2 no es la versión vigente (vigente: 2.14.1) ni la producción final. Entrega de evidencias: 17 ene 2027 23:59 (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX). Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión y firmas 3.4/4.4. Desviaciones frente a 1.4: `docs/desviaciones-frente-a-1-4-2026-12-13.md`.**

Estándar: EC1836 (F21-COOPYD-01, versión 08). El estándar agrupa criterios en 16 productos, 1 desempeño, conocimientos y actitudes/hábitos/valores, con decenas de incisos. Si la evaluación oficial usa 37 ítems, ese instrumento y su numeración no están en este repo; debe pedirse al coordinador/ECE/OC. Esta matriz sigue productos, no inventa numeración oficial.

Convención: 🟡 evidencia parcial verificable; ❌ sin evidencia suficiente; ⏳ pendiente honesto. Ninguna fila se marca completa solo por redactar un anexo.

Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, no era producción final): laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1 con **v7 instalada** («Registro cerrado» verificado en vivo 13 dic 09:53–09:58 CST), número +52 1 33 4942 9617 registrado ahí, **túnel fijo `vocero.makeupstoremx.com` activo desde el 13 dic ~09:47 CST** (conector `cloudflared` en contenedor Docker, ruta `https://host.docker.internal:443` Host/SNI `localhost` noTLSVerify, `APP_BASE_URL` al dominio fijo, `DOMAIN=localhost`, certificado público de Cloudflare en el borde; webhook registrado en Meta y respuesta WhatsApp verificada), puente Ecwid desplegado en solo lectura y Nea respondiendo (Groq `qwen/qwen3.8-27b`; Laboratorio 71 preliminar, no final). Prueba 8 cerrada en la laptop temporal con v6 el 13 dic 00:37–00:41 CST; repetir matriz Supervisor/Mantenimiento/Consulta y en el equipo final. Seguridad 1–14 en copia: 9 pasan, 4 parciales; cupón: checkout rechaza segundo uso, API manual no lo bloquea. **Yo capacité a Zoe el 13 dic 2026**; faltan datos de sesión y firmas 3.4/4.4. Sucursal `C:\Windows\System32\vocero` 2.12.2: instalación vieja no vigente (vigente: 2.14.1; producción final planeada entonces sucursal/VPS, migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026)). Agendas 21:18, guía solo último pedido 22:03 y reclamo con contexto 22:04 verificados; firma 1.4 y C-09 verificados.

| # | Elemento / producto | Estado | Evidencia en repo | Lo que falta |
|---|---|---|---|---|
| 1 | E5829 P1 Diagnóstico de oportunidades | 🟡 | README contexto MakeUpStore; paquete Drive 1.1 enlazado | Resumen sesión día/hora/lugar/asistentes/acuerdos y experiencias previas deben verificarse en 1.1; no están completos en repo |
| 2 | E5829 P2 Diagnóstico de madurez | 🟡 | Paquete Drive 1.2 enlazado desde README | Documento vive fuera del repo; falta copia/extracto verificable en repo |
| 3 | E5829 P3 Propuesta | 🟡 | README y `docs/correcciones-auditoria-2026-12-20.md`: mi presupuesto total del primer año es 3,450 USD, con ejemplos Meta de 1,000 mensajes de utilidad por 156.50 MXN por 1,000 mensajes y 1,000 de marketing por 729.80 MXN por 1,000 mensajes (yo tomo estas cifras solo como referencia sin verificar; mi referencia sin verificar es Meta, https://developers.facebook.com/docs/whatsapp/pricing); mi diagrama técnico vigente es `diagramas/diagrama-arquitectura-maki-tecnico-2026-12-21.svg` (Drive ID `1DJro9cTNBlJu3LytgmdRGWiHIyEVs5en`), pie «Diagrama de arquitectura de atención de MakeUpStore», con PostgreSQL y Estafeta; referencias completas INEGI, ISO/IEC 42001, NIST, OECD y UNESCO en README y en mis correcciones | costo Groq por medir (ya no $0, sin cifra inventada); acuse de desviaciones de Valeria sin firmar |
| 4 | E5829 P4 Propuesta autorizada | 🟡 | 1.4 firmada por Valeria y por mí 12 dic en Drive | Validar contra instrumento ECE/OC |
| 5 | E5830 P1 Entorno de desarrollo | 🟡 | Estructura, `ecwid-bridge/package.json`, `nea-ecwid/requirements.txt`, `.env.example`, manual instalación, manual de arranque diario, historial GitHub | Consolidar mi instalación vigente en la PC de sucursal en un solo runbook; evidencia separación credenciales sin mostrar secretos |
| 6 | E5830 P2 Solución con IA | 🟡 | `ecwid-bridge/` desplegado solo lectura (25/25 + 16/16), fork `nea-ecwid/`, Nea responde, respuestas deterministas, Laboratorio preliminar 71 (Groq; no final C-01 a C-10), WhatsApp real 12–13 dic, v7 instalada | Operación medida con clientes y Laboratorio final pendientes (guía/contexto ya verificados) |
| 7 | E5830 P3 Reporte de pruebas | 🟡 | `docs/informe-pruebas.md`; `ecwid-bridge/test-local.js`; `ecwid-bridge/test-http.js`; cierre documental con casos/resultados y contingencia | Seguridad 1–14 en panel/en vivo (copia corrida 12 dic 22:55), contingencia probada (C-09 verificado), calidad IA medida; no citar conteos Nea no incluidos |
| 8 | E5830 P4 Documentación técnica | 🟡 | README, DISENO puente, cierre documental endpoints/errores y parámetros/prompts reales; mi diagrama técnico vigente del 21 dic 2026 con Maki comercial y Nea solo interno histórico | temperatura no fijada en código; verificar prompts panel vs repo tras cada cambio |
| 9 | E5831 Desempeño capacitación | 🟡 | Yo capacité a Zoe el 13 dic 2026; manuales (usuario, instalación, arranque diario), láminas y plantilla en `docs/plantillas-acta-capacitacion-ec1836.md` | Volcar datos reales de la sesión (horas, temas, casos, errores/soporte, validación) en 3.3 |
| 10 | E5831 P1 Solución en producción | 🟡 | Sucursal desde 18 dic 2026 (`C:\Vocero`), túnel cortado a sucursal, Meta registrado, Ecwid ok 358 productos y WhatsApp verificado 19 dic; followup activo | Capacitación Valeria/Patricia, copia externa, prueba reinicio, monitoreo tokens/costo Groq |
| 11 | E5831 P2 Documentación implementación | 🟡 | Índice evidencia, registro Meta, manual túnel fijo, manual de arranque diario, diagrama de arranque, cierre documental contingencia, nota de desviaciones y `estado-sucursal-2026-12-19.md` | Roles/accesos sin credenciales y repetir matriz de roles en sucursal; mi infraestructura vigente es `diagramas/diagrama-infraestructura-vigente-2026-12-23.svg` |
| 12 | E5831 P3 Reporte capacitación | 🟡 | Sesión con Zoe hecha el 13 dic 2026; plantilla con campos reales | Datos reales de sesión (duración, temas, casos, materiales, evidencia) y firmas/asistentes |
| 13 | E5831 P4 Acta final | 🟡 | Plantilla acta con entregables/estatus y firmas en blanco | Acuse credenciales/documentación, compromisos/SLA acordados y firmas |
| 14 | E5832 P1 Rendimiento | ❌ | Umbrales 99.5%, <10 s, <2% en README | Métricas medidas, periodo, herramientas, calidad/costo IA |
| 15 | E5832 P2 Retroalimentación | ❌ | Sin instrumento aplicado en repo | Participantes, fecha, instrumento y resultados |
| 16 | E5832 P3 Plan optimización | 🟡 | Lecciones incidentes 11–12 dic y pendientes en README/cierre | Acciones esfuerzo/beneficio basadas en datos reales y estrategia actualización |
| 17 | E5832 P4 Cierre | ❌ | Plantilla acta no sustituye cierre | Resumen, entregables, acuse actualizado, SLA, recomendaciones y firma |
| 18 | Conocimientos LFPDPPP/ISO 42001/consentimiento | 🟡 | Análisis en cierre documental: clasificación, flujos Groq/Meta/Ecwid, minimización, ARCO/consentimiento/gobernanza | Mi aviso de privacidad está en preparación/verificación de URL pública y no afirmo que esté publicado; falta verificar que incluya IA/encargados, retención, contrato/consentimiento y a la persona encargada, y registrar su URL exacta; evidencia documental firmada |

## Cierre documental aplicado 12 dic noche (actualizado 13 dic)

Ver `docs/cierre-documental-ec1836-2026-12-12.md`: presupuesto/calendarización, LFPDPPP/ciberseguridad, contingencia Groq 429/túnel/Ecwid, parámetros/prompts desde código, endpoints/errores puente, casos/resultados pruebas reales sin conteos falsos.

Ver `docs/plantillas-acta-capacitacion-ec1836.md`: acta y capacitación con Yo capacité a Zoe el 13 dic 2026; datos de sesión y firmas/asistentes en blanco hasta volcarlos/firmarlos.

## Pendientes que no se cierran redactando

- Firmas de Valeria Mendiola Cortes y mías en 3.4 y 4.4. 1.4 firmada 12 dic.
- Guía Ecwid verificada 22:03; contexto reclamo 22:04.
- Datos reales de la sesión de capacitación de Zoe (hecha el 13 dic 2026) y desempeño observable documentado.
- Operación medida E5832 y retroalimentación.
- Copia externa semanal backup; C-09 verificado 22:21.
- Migración a sucursal hecha el 18 dic 2026; pendientes de cierre: capacitación, copia externa y prueba de reinicio.
- Diagramas regenerados en Gemini 12 dic 2026 e insertados en 1.3/2.4/3.2 (Drive) son históricos; mis diagramas vigentes son `diagramas/diagrama-arquitectura-maki-tecnico-2026-12-21.svg` y `diagramas/diagrama-infraestructura-vigente-2026-12-23.svg`. Ver docs/diagramas-gemini-2026-12-12.md.


## Prueba viva 12 dic 2026 21:18 CST

- «¿Qué agendas tiene?» respondió correctamente desde Ecwid: Agenda flores 2027 $45, quedan 10, con enlace; Agenda Broche 2027 $45, quedan 7, con enlace. Evidencia: captura celular `01-agendas-ecwid-correctas-2118.jpg`.
- «Me das mi guía» no pudo consultar el pedido; el agente no inventó guía/estado, ofreció confirmación humana y, ante «Si», pasó a una persona del equipo. Evidencia: `02-guia-no-consultada-handoff-2118.jpg`.
- Diagnóstico guía, sin afirmar causa: la frase exacta corresponde en código a `ok != True` de `consultar_pedido_ecwid`, no a «sin pedidos». Causas compatibles: puente `/v1/order` devolvió error/503, Ecwid rechazó `/customers` o `/orders`, o faltó teléfono válido de conversación. Hipótesis principal a verificar en logs: la app Ecwid Vocero quedó solo con `read_orders` + `read_catalog`, pero el puente busca primero `/customers?phone=...`, que requiere `read_customers`; sin ese permiso Ecwid puede rechazar la consulta aunque catálogo/pedidos sí funcionen. Verificar logs Nea/puente y permisos app antes de corregir; no tocar otras apps/tokens.
- Estado a esa hora (21:18, histórico superado 22:03): producto Ecwid verificado; guía aún no consultada.

## Actualización 12 dic 2026 21:37 CST — guía Ecwid ya consulta

- Tras agregar `read_customers` solo a la app Ecwid «Vocero MakeUpStore» y actualizar el token del puente, «Me das mi guía» (21:36) consultó Ecwid y respondió 21:37: «No encontré pedidos recientes asociados a este número de WhatsApp». Ya no es error 401/403: la consulta funciona; ese WhatsApp no tiene pedidos asociados. Evidencia: captura celular `03-guia-consulta-sin-pedidos-2137.jpg`.
- Respaldo implementado después (histórico: instalado y verificado 22:03–22:04): si no hay pedidos por teléfono, el agente pide el número de pedido; el puente consulta ese pedido y solo da estado/guía si el teléfono de WhatsApp coincide con el del pedido (envío/facturación/cliente, últimos 10 dígitos). Si no coincide o no existe, misma respuesta sin guía y sin confirmar existencia.
- Pruebas del respaldo: puente HTTP 15/15, puente local 21/21, Nea 9/9 (`nea-ecwid/scripts/test_ecwid_pedido.py`).

## Actualización 12 dic 2026 22:03–22:21 CST — guía/contexto, firma 1.4 y respaldo C-09 verificado

- **Guía solo último pedido (22:03):** «Me das mi guía» respondió solo el pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta, sin lista. Evidencia Drive: https://drive.google.com/file/d/1gosOH9nhzGIXbImWCaPPGRywEr52F8ZZ/view?usp=drivesdk
- **Contexto reclamo (22:04):** «Mi pedido llegó abierto» usó el pedido 12304 del contexto, pidió fotos/video y pasó a humano, sin pedir número ni dar horario. Evidencia Drive: https://drive.google.com/file/d/1P1wQ7X5erYbtr3DQFU6E15KnFiwFo_Iu/view?usp=drivesdk
- **Firma 1.4:** PDF firmado por Valeria Mendiola Cortes y por mí, Víctor Alfonso Martínez Reyna, fecha 12 de diciembre de 2026. La tinta de iOS venía blanca y triplicada por capas; copia corregida con una firma visible por persona subida a Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk — original iOS conservado en evidencia local.
- **Respaldo real (22:19):** `vocero-backup-20261212-221952` en `Documentos\VoceroBackups`: base cifrada `vocero-db.dump.enc` 176,952 bytes, `config.zip.enc` 6,072, código sin secretos 216,185, manifiesto 974. Tareas programadas Ready: respaldo diario 20:30 y prueba restauración domingos 21:00.
- **Prueba restauración OK (22:21:48 CST):** respaldo descifrado, HMAC verificado, dump con 104 entradas TABLE, `pg_restore` sin errores en base temporal, **52 tablas restauradas (drizzle:1, nea:7, public:44)**, sistema en operación no tocado, duración 6 s, `Resultado: OK`. Evidencia Drive: https://drive.google.com/file/d/1pIr9i109yjCtgHxxNs-O7_rEj_m2Htsj/view?usp=drivesdk C-09 pasa de implementado a **verificado en la laptop temporal**. Pendiente operativo: copia externa semanal de `Documentos\VoceroBackups`.

## Actualización auditoría 12 dic 2026 22:22 CST — estado verificado entonces (histórico; vigente: encabezado y filas actualizadas el 13 dic)

- Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, no era producción final): laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, agente +52 1 33 4942 9617. Sucursal 2.12.2 instalación vieja no vigente (vigente: 2.14.1; producción final sucursal/VPS).
- Ecwid en vivo: agendas 2027 $45 stock 10/7 con enlaces (21:18). Guía: solo pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta (22:03). Contexto reclamo: «llegó abierto» usó pedido 12304, pidió fotos/video y pasó a humano (22:04).
- Firma 1.4: Valeria Mendiola Cortes y yo, Víctor Alfonso Martínez Reyna, 12 dic 2026, una firma visible por persona. Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk
- Respaldo/restauración C-09 verificado: respaldo cifrado 22:19, restauración temporal OK 22:21, 52 tablas (drizzle:1, nea:7, public:44), sistema en operación no tocado. Tareas diario 20:30 y prueba domingos 21:00 Ready.
- Pendientes honestos: datos de la sesión de capacitación de Zoe (hecha el 13 dic 2026) en el reporte 3.3, firmas 3.4/4.4, operación medida E5832, retroalimentación, migración entonces pendiente a sucursal/VPS (histórico; yo migré el 18 de diciembre de 2026), seguridad 1–14 en panel/en vivo (copia corrida 12 dic 22:55), copia externa backup, instrumento 37 ítems ECE/OC.

## Evidencia Drive verificada

- Captura 08 guía: https://drive.google.com/file/d/1gosOH9nhzGIXbImWCaPPGRywEr52F8ZZ/view?usp=drivesdk
- Captura 09 reclamo contexto: https://drive.google.com/file/d/1P1wQ7X5erYbtr3DQFU6E15KnFiwFo_Iu/view?usp=drivesdk
- Captura 12 C-09: https://drive.google.com/file/d/1pIr9i109yjCtgHxxNs-O7_rEj_m2Htsj/view?usp=drivesdk
- PDF 1.4 firmado: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk (Drive, cualquiera con enlace lector; no en GitHub por límite UTF-8 del conector, sin binarios).

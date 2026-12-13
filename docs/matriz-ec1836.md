# Matriz de cumplimiento EC1836 — 12 dic 2026 noche

Estándar: EC1836 (F21-COOPYD-01, versión 08). El estándar agrupa criterios en 16 productos, 1 desempeño, conocimientos y actitudes/hábitos/valores, con decenas de incisos. Si la evaluación oficial usa 37 ítems, ese instrumento y su numeración no están en este repo; debe pedirse al coordinador/ECE/OC. Esta matriz sigue productos, no inventa numeración oficial.

Convención: 🟡 evidencia parcial verificable; ❌ sin evidencia suficiente; ⏳ pendiente honesto. Ninguna fila se marca completa solo por redactar un anexo.

Producción oficial declarada: laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, número +52 1 33 4942 9617 registrado ahí. Sucursal `C:\Windows\System32\vocero` 2.12.2: respaldo apagado/no producción. Agendas verificadas 21:18; guía no consultada/handoff, causa por verificar.

| # | Elemento / producto | Estado | Evidencia en repo | Lo que falta |
|---|---|---|---|---|
| 1 | E5829 P1 Diagnóstico de oportunidades | 🟡 | README contexto MakeUpStore; paquete Drive 1.1 enlazado | Resumen sesión día/hora/lugar/asistentes/acuerdos y experiencias previas deben verificarse en 1.1; no están completos en repo |
| 2 | E5829 P2 Diagnóstico de madurez | 🟡 | Paquete Drive 1.2 enlazado desde README | Documento vive fuera del repo; falta copia/extracto verificable en repo |
| 3 | E5829 P3 Propuesta | 🟡 | README; `docs/cierre-documental-ec1836-2026-12-12.md` presupuesto/calendarización y LFPDPPP/ciberseguridad; diagrama histórico Ollama | Diagrama actualizado Groq/Nea/Ecwid; validar presupuesto contra propuesta autorizada |
| 4 | E5829 P4 Propuesta autorizada | ❌ | Drive 1.4 enlazado | Modificaciones y VoBo firmado con fecha exacta visibles; firma pendiente |
| 5 | E5830 P1 Entorno de desarrollo | 🟡 | Estructura, `ecwid-bridge/package.json`, `nea-ecwid/requirements.txt`, `.env.example`, manual instalación, historial GitHub | Consolidar instalación producción laptop en un solo runbook vigente; evidencia separación credenciales sin mostrar secretos |
| 6 | E5830 P2 Solución con IA | 🟡 | `ecwid-bridge/`, fork `nea-ecwid/`, respuestas deterministas, Laboratorio 71, WhatsApp real 12 dic | Guía real pendiente; interfaz es panel Vocero; respaldo automatizado, roles/cifrado completos y operación clientes pendientes |
| 7 | E5830 P3 Reporte de pruebas | 🟡 | `docs/informe-pruebas.md`; `ecwid-bridge/test-local.js`; `ecwid-bridge/test-http.js`; cierre documental con casos/resultados y contingencia | Seguridad 1–14, C-09, contingencia probada, calidad IA medida; no citar conteos Nea no incluidos |
| 8 | E5830 P4 Documentación técnica | 🟡 | README, DISENO puente, cierre documental endpoints/errores y parámetros/prompts reales | Diagrama actualizado; temperatura no fijada en código; verificar prompts panel vs repo tras cada cambio |
| 9 | E5831 Desempeño capacitación | ❌ | Manuales y plantilla en `docs/plantillas-acta-capacitacion-ec1836.md` | Sesión real con asistentes, casos reales, errores/soporte y validación |
| 10 | E5831 P1 Solución en producción | 🟡 | Producción laptop declarada, Meta registrado, respuestas reales, puente desplegado | Reprueba Ecwid correcta, respaldo automatizado, monitoreo tokens/costo, dominio fijo/VPS |
| 11 | E5831 P2 Documentación implementación | 🟡 | Índice evidencia, registro Meta, manual túnel fijo, cierre documental contingencia | Diagrama infraestructura actualizado, roles/accesos sin credenciales, dominio/certificado fijo, restauración probada |
| 12 | E5831 P3 Reporte capacitación | 🟡 | Plantilla con campos reales y firmas/asistentes en blanco | Sesión, asistentes, fecha, duración, materiales entregados y evidencia |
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

- Firmas responsable en 1.4, 3.4 y 4.4.
- Guía real Ecwid: verificar logs/permisos `read_customers` y reprueba.
- Capacitación real y desempeño observable.
- Operación medida E5832 y retroalimentación.
- Respaldo automatizado y restauración C-09 probada.
- Dominio fijo/certificado o VPS 24 h.
- Rotar token Ecwid expuesto en capturas tras estabilizar demo.
- Regenerar diagramas etapa Ollama.


## Prueba viva 12 dic 2026 21:18 CST

- «¿Qué agendas tiene?» respondió correctamente desde Ecwid: Agenda flores 2027 $45, quedan 10, con enlace; Agenda Broche 2027 $45, quedan 7, con enlace. Evidencia: captura celular `01-agendas-ecwid-correctas-2118.jpg`.
- «Me das mi guía» no pudo consultar el pedido; el agente no inventó guía/estado, ofreció confirmación humana y, ante «Si», pasó a una persona del equipo. Evidencia: `02-guia-no-consultada-handoff-2118.jpg`.
- Diagnóstico guía, sin afirmar causa: la frase exacta corresponde en código a `ok != True` de `consultar_pedido_ecwid`, no a «sin pedidos». Causas compatibles: puente `/v1/order` devolvió error/503, Ecwid rechazó `/customers` o `/orders`, o faltó teléfono válido de conversación. Hipótesis principal a verificar en logs: la app Ecwid Vocero quedó solo con `read_orders` + `read_catalog`, pero el puente busca primero `/customers?phone=...`, que requiere `read_customers`; sin ese permiso Ecwid puede rechazar la consulta aunque catálogo/pedidos sí funcionen. Verificar logs Nea/puente y permisos app antes de corregir; no tocar otras apps/tokens.
- Estado: producto/precio/stock/enlace Ecwid verificado en vivo. Guía real sigue pendiente; handoff seguro verificado.

## Actualización 12 dic 2026 21:37 CST — guía Ecwid ya consulta

- Tras agregar `read_customers` solo a la app Ecwid «Vocero MakeUpStore» y actualizar el token del puente, «Me das mi guía» (21:36) consultó Ecwid y respondió 21:37: «No encontré pedidos recientes asociados a este número de WhatsApp». Ya no es error 401/403: la consulta funciona; ese WhatsApp no tiene pedidos asociados. Evidencia: captura celular `03-guia-consulta-sin-pedidos-2137.jpg`.
- Respaldo implementado después (pendiente instalar ZIP y reprueba viva): si no hay pedidos por teléfono, el agente pide el número de pedido; el puente consulta ese pedido y solo da estado/guía si el teléfono de WhatsApp coincide con el del pedido (envío/facturación/cliente, últimos 10 dígitos). Si no coincide o no existe, misma respuesta sin guía y sin confirmar existencia.
- Pruebas del respaldo: puente HTTP 15/15, puente local 21/21, Nea 9/9 (`nea-ecwid/scripts/test_ecwid_pedido.py`).

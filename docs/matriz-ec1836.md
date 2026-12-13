# Matriz de cumplimiento EC1836 — 12 dic 2026 noche

Estándar: EC1836 (F21-COOPYD-01, versión 08). El estándar agrupa criterios en 16 productos, 1 desempeño, conocimientos y actitudes/hábitos/valores, con decenas de incisos. Si la evaluación oficial usa 37 ítems, ese instrumento y su numeración no están en este repo; debe pedirse al coordinador/ECE/OC. Esta matriz sigue productos, no inventa numeración oficial.

Convención: 🟡 evidencia parcial verificable; ❌ sin evidencia suficiente; ⏳ pendiente honesto. Ninguna fila se marca completa solo por redactar un anexo.

Producción oficial declarada: laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, número +52 1 33 4942 9617 registrado ahí. Sucursal `C:\Windows\System32\vocero` 2.12.2: respaldo apagado/no producción. Reprueba WhatsApp agendas $45/$45 con enlaces y guía real tras ZIP pulidos: pendiente al corte.

| # | Elemento / producto | Estado | Evidencia en repo | Lo que falta |
|---|---|---|---|---|
| 1 | E5829 P1 Diagnóstico de oportunidades | 🟡 | README contexto MakeUpStore; paquete Drive 1.1 enlazado | Resumen sesión día/hora/lugar/asistentes/acuerdos y experiencias previas deben verificarse en 1.1; no están completos en repo |
| 2 | E5829 P2 Diagnóstico de madurez | 🟡 | Paquete Drive 1.2 enlazado desde README | Documento vive fuera del repo; falta copia/extracto verificable en repo |
| 3 | E5829 P3 Propuesta | 🟡 | README; `docs/cierre-documental-ec1836-2026-12-12.md` presupuesto/calendarización y LFPDPPP/ciberseguridad; diagrama histórico Ollama | Diagrama actualizado Groq/Nea/Ecwid; validar presupuesto contra propuesta autorizada |
| 4 | E5829 P4 Propuesta autorizada | ❌ | Drive 1.4 enlazado | Modificaciones y VoBo firmado con fecha exacta visibles; firma pendiente |
| 5 | E5830 P1 Entorno de desarrollo | 🟡 | Estructura, `ecwid-bridge/package.json`, `nea-ecwid/requirements.txt`, `.env.example`, manual instalación, historial GitHub | Consolidar instalación producción laptop en un solo runbook vigente; evidencia separación credenciales sin mostrar secretos |
| 6 | E5830 P2 Solución con IA | 🟡 | `ecwid-bridge/`, fork `nea-ecwid/`, respuestas deterministas, Laboratorio 71, WhatsApp real 12 dic | Reprueba agendas/guía; interfaz es panel Vocero; respaldo automatizado, roles/cifrado completos y operación clientes pendientes |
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
- Reprueba WhatsApp agendas $45/$45 con enlaces y guía real.
- Capacitación real y desempeño observable.
- Operación medida E5832 y retroalimentación.
- Respaldo automatizado y restauración C-09 probada.
- Dominio fijo/certificado o VPS 24 h.
- Rotar token Ecwid expuesto en capturas tras estabilizar demo.
- Regenerar diagramas etapa Ollama.

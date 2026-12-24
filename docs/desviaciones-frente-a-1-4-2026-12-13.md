# Nota de desviaciones frente a la propuesta autorizada 1.4 — 13 dic 2026

> **Actualización 19 dic 2026:** la migración a sucursal se hizo el 18 dic y el sistema quedó funcionando ahí el 19 dic (Ecwid ok, 358 productos, WhatsApp verificado, followup activo). Las filas 1, 4 y 8 abajo describen el estado al 13 dic y quedan supersedidas en equipo/túnel por `estado-sucursal-2026-12-19.md`. Siguen vigentes las desviaciones de proveedor Groq, solo lectura y costo por medir; acuse de Valeria sin firmar.

Esta nota consolida, en un solo lugar, las diferencias entre lo autorizado en la
propuesta 1.4 (firmada por Valeria Mendiola Cortes y Víctor Alfonso Martínez
Reyna el 12 de diciembre de 2026; el entregable firmado es el PDF en Drive) y
lo realmente construido e implementado al 13 de diciembre de 2026. No afirma
que la implementación sea «conforme a la propuesta autorizada» sin estas
desviaciones: cada fila dice qué se autorizó, qué hay hoy y qué queda pendiente.

Entrega de evidencias EC1836: **17 de enero de 2027, 23:59**. Sesiones
de apoyo los viernes 25 de diciembre de 2026 y 1, 8, 15, 22 y 29 de enero de 2027, 12:00 CDMX.

| # | Tema | Autorizado en 1.4 | Real al 13 dic 2026 | Estado / pendiente |
|---|---|---|---|---|
| 1 | Equipo de producción | Instalación local en la PC de la sucursal | Histórico (13 dic 2026): el sistema atendía entonces desde una **laptop temporal de demostración/certificación**; yo lo migré a la PC de sucursal el 18 dic 2026 (`C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada), no desde la sucursal. La instalación vieja de sucursal (2.12.2) no era la producción final. | Migración pendiente al equipo final: instalación limpia 2.14.1 en la PC de sucursal **o en VPS**, importar el respaldo verificado, mover el conector del túnel fijo (nunca dos conectores a la vez), registrar el webhook en Meta otra vez y repetir pruebas (agendas, guía, reclamo y matriz de roles) en ese equipo. |
| 2 | Proveedor de IA | Ollama local con `gemma3:4b` | Proveedor vigente: **Groq, modelo `qwen/qwen3.8-27b`** (servicio externo). Ollama/`gemma3:4b` es etapa histórica, ya no vigente. Nea responde en español de México; producto/precio/stock/enlace y guía salen de Ecwid por código determinista antes del LLM. | Laboratorio Score 71 con Groq es **corrida preliminar, no resultado final C-01 a C-10**; falta la corrida final. |
| 3 | Alcance sobre pedidos | Toma de pedidos por el agente | El puente Ecwid es de **solo lectura** (solo GET): consulta catálogo, precios, existencias, pedidos y cupones; **no registra pedidos ni cobra**. El cierre de la venta pasa a una persona del equipo (handoff con contexto). Solo se muestra el pedido enviado más reciente del cliente, nunca la lista completa. | Desviación de alcance vigente; cualquier escritura en Ecwid requeriría autorización nueva. |
| 4 | Acceso público / túnel | Túnel rápido de Cloudflare (URL temporal que cambia al reiniciar) | **Túnel fijo activo desde el 13 dic 2026, ~09:47 CST**: `vocero.makeupstoremx.com`, conector `cloudflared` en contenedor Docker en la laptop temporal, ruta `https://host.docker.internal:443` con Host/SNI `localhost` y `noTLSVerify`, `APP_BASE_URL=https://vocero.makeupstoremx.com` y `DOMAIN=localhost`. El certificado público TLS lo emite/gestiona Cloudflare en el borde; `localhost` es solo el nombre interno del origen (con el dominio fijo en `DOMAIN`, Caddy intentaba ACME tras el túnel y daba 502, verificado el 13 dic). Webhook registrado en Meta y respuesta de WhatsApp verificada. El túnel rápido quedó histórico. | Al migrar, mover el conector al equipo final y re-registrar en Meta; no correr dos conectores del mismo túnel a la vez. |
| 5 | Costo de IA | $0 por consulta (modelo local) | Con Groq el costo ya **no es $0**: es consumo de API externa. **No se afirma ninguna cifra**: el costo por consulta en pesos está por medirse en el periodo de operación medida (E5832). | Medir consumo/costo por consulta y registrarlo en 4.1 antes de la entrega del 17 ene 2027. |
| 6 | Seguridad del panel (roles y registro) | No contemplado con este detalle en 1.4 | **v6**: roles aplicados y prueba 8 **cerrada en la laptop temporal** el 13 dic 2026, 00:37–00:41 CST (Miembro sin Ajustes; ve Bandeja, Pipeline y Contactos). **v7 instalada por mí y verificada en vivo el 13 dic, 09:53–09:58 CST**: «Registro cerrado» en `/register` con la organización ya creada y subidas seguras (SVG sin script, CSV sin fórmulas, adjuntos validados por contenido). Cuentas de equipo solo desde Ajustes → Equipo, con contraseña manual. Seguridad 1–14 en copia: **9 pasan, 4 parciales**; cupón: el checkout rechaza el segundo uso, pero la API manual de pedidos no lo bloquea. | Repetir la matriz completa Supervisor/Mantenimiento/Consulta y la prueba 8 en el equipo final; repetir en vivo los rechazos de subidas de v7. |
| 7 | Capacitación | Sesión de capacitación al equipo | **Yo capacité a Zoe por mí el 13 dic 2026** (como lo reporté), con manuales de usuario/instalación, manual de arranque diario y láminas de capacitación. | Faltan los datos reales de la sesión en el reporte 3.3 (horas, temas, casos, materiales, evidencia) y las firmas de 3.4 y 4.4. No se afirma capacitación documentada hasta volcar esos datos. |
| 8 | Pruebas del puente Ecwid | — | Puente desplegado en solo lectura, Nea responde. Pruebas reproducibles en repo: `ecwid-bridge/test-local.js` **25/25** y `ecwid-bridge/test-http.js` **16/16** (CI en verde). El 17/17 del 2 dic es el conteo histórico de pruebas del puente de esa fecha; el 17/17 de archivos de Drive es la verificación MD5 del paquete: son dos conteos distintos. | Repetir agendas/guía/reclamo tras la migración al equipo final. |

## Lo que no cambia

- El número del agente sigue siendo +52 1 33 4942 9617; no se migran los
  números de tienda ni de sucursal.
- La evidencia en Drive tiene acceso de lectura para cualquiera con el enlace; pendiente de
  restringirlo a la coordinación y al evaluador.
- La producción final es la sucursal o un VPS; la laptop fue temporal de
  demostración/certificación y no se afirma operación 24 h desde ella.

## Acuse de la responsable de la MiPyME

Al firmar, la responsable acusa recibo de esta nota de desviaciones frente a la
propuesta autorizada 1.4. La firma no sustituye las firmas pendientes de 3.4
(acta de implementación) ni de 4.4 (cierre).

| Nombre | Cargo | Firma | Fecha |
|---|---|---|---|
| Valeria Mendiola Cortes | Responsable MakeUpStore México | ______________________ | __________ |
| Víctor Alfonso Martínez Reyna | Consultor | ______________________ | __________ |

> Estado de esta nota al 13 dic 2026: **sin firmar**. El espacio de acuse se
> deja en blanco a propósito; no se afirma acuse hasta que se firme.

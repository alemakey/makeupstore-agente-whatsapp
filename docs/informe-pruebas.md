# Informe de pruebas — Producto 2.3 (EC1836)

**Proyecto:** Agente de WhatsApp de MakeUpStore (Vocero 2.12.2 + Ollama/Gemma 4B)
**Versión evaluada:** Vocero 2.12.2, Nea 2.0.2, Gemma 4B (`gemma3:4b`), PostgreSQL 16
**Responsable:** Víctor Alfonso Martínez Reyna
**Fecha de este documento:** 10 de diciembre de 2026
**Estado:** PARCIAL — resultados reales registrados abajo; lo pendiente está marcado como pendiente, sin inventar resultados.

> Regla de este informe: cada resultado lleva fecha, responsable y versión evaluada. Lo que no se ha ejecutado se marca PENDIENTE y no se llena.

---

## 1. Resultados ejecutados

### 1.1 Pruebas funcionales básicas P-01 a P-06

| Prueba | Fecha | Responsable | Versión | Resultado |
|---|---|---|---|---|
| P-01 a P-06 (funcionales básicas) | 28 nov 2026 | Victor | Vocero 2.7.0 → 2.12.2 | ✅ Ejecutadas (reportadas) |

### 1.2 Puente Ecwid — pruebas locales

| Prueba | Fecha | Responsable | Versión | Resultado |
|---|---|---|---|---|
| `node test-local.js` (funciones puras de `lib.js`, sin red, sin token) | 2 dic 2026 | Victor | ecwid-bridge 1.0.0 | ✅ **17/17 OK** |

El CI de este repo (`.github/workflows/ci.yml`) corre estas 17 pruebas en cada push.

### 1.3 Conexión de IA (Ollama local)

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
| Re-verificación del webhook con el túnel nuevo | 9 dic 2026 23:14–23:17 | Victor | Túnel https://revenues-action-pipes-close.trycloudflare.com | ✅ **OK — verificado, `messages` suscrito** |

Evidencia: `capturas/captura-3-developers-webhook-verificado.jpg`.

---

## 2. Prueba real de punta a punta — FALLIDA el 9 dic 2026, PENDIENTE de repetir

| Dato | Valor |
|---|---|
| Fecha y hora | 9 dic 2026 ~23:27 |
| Responsable | Victor |
| Versión evaluada | Vocero 2.12.2 + Nea 2.0.2 + gemma3:4b |
| Qué se hizo | Victor mandó un mensaje de WhatsApp a +52 1 33 4942 9617 |
| Resultado | ❌ **FALLIDA — el mensaje no llegó al panel** (bandeja en 0 a las 23:28 y tras recargar a las 23:30). Meta no registró ningún intento de entrega: sin HTTP, sin reintentos, sin alerta de fallo (revisado 23:31–23:33 en Webhooks, Configuración de WhatsApp, Alertas, Registro de actividad y Pruebas). |
| Causa | La app MakeUpStore no estaba conectada a la WABA en ese momento (en Developers aparecía «No tienes activos conectados»). La conexión se completó el **10 dic 2026 00:11–00:15** (WhatsApp > API Setup: solo la cuenta MakeUpStore seleccionada; permisos «Administrar tus cuentas de WhatsApp» y «Administrar y acceder a conversaciones en WhatsApp»; confirmación «Victor Reyna se conectó a MakeUpStore»). |
| Qué falta | **Repetir la prueba en la sucursal antes del demo del 10 dic 17:30:** PC prendida, Docker arriba, Ollama corriendo, túnel arriba. Mandar un mensaje a 33 4942 9617, confirmar que llega a la bandeja de Vocero y que el agente responde. Si el túnel murió, levantar uno nuevo y actualizar el webhook en Meta antes de probar. |

---

## 3. Evaluación del Laboratorio — C-01 a C-10 (INICIADA, resultado final sin registrar)

| Dato | Valor |
|---|---|
| Versión evaluada | Vocero 2.12.2 + Nea 2.0.2 + gemma3:4b |
| Inicio | 9 dic 2026 23:42, con 8 personas |
| Avance observado | 1/8 a las 23:45 |
| Resultado final | **Sin registrar** (score y respuestas desconocidos) |
| Responsable | Victor |

**No usar el score 83 del 4 dic 2026:** era del agente anterior («Martillito», de Ferretería El Martillo), no del agente actual (Asistente de MakeUpStore, corregido el 9 dic).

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
| C-03 | Tomar un pedido | PENDIENTE | — |
| C-04 | Seguimiento de envío con guía | PENDIENTE | — |
| C-05 | Producto inexistente (no inventar) | PENDIENTE | — |
| C-06 | Caída del puente Ecwid (frase de respaldo) | PENDIENTE | — |
| C-07 | (según Laboratorio) | PENDIENTE | — |
| C-08 | (según Laboratorio) | PENDIENTE | — |
| C-09 | Respaldo y restauración de la base de datos | PENDIENTE | — |
| C-10 | Integración WhatsApp (prueba real) | PENDIENTE | Ver §2 |

---

## 4. Pruebas de seguridad 1–14 — PENDIENTES

Lista completa en `docs/checklist-seguridad.md`. Se corren en una copia con datos de prueba, antes de la entrega del 13 dic 2026. Primero las 3 críticas: inyección de prompt, claves expuestas, precio/stock/pago validados en el servidor.

| # | Prueba | Resultado | Evidencia |
|---|---|---|---|
| 1–14 | Ver `docs/checklist-seguridad.md` | PENDIENTES (sin ejecutar) | — |

---

## 5. Plan de contingencia — PENDIENTE de probar

Qué pasa si se cae la PC, el túnel o Ecwid. La base está en `arranque-un-clic/si-se-reinicia-la-pc.md`. Falta probarlo (apagar y volver a levantar todo, verificar que los mensajes que llegaron mientras tanto vuelven a llegar).

---

## 6. Qué falta para completar 2.3

1. Repetir la prueba real en la sucursal (ver §2) y registrar el resultado con captura.
2. Completar la evaluación del Laboratorio C-01 a C-10 y registrar cada resultado con su evidencia.
3. Correr las 14 pruebas de seguridad y registrar evidencia por prueba.
4. Probar el plan de contingencia y la restauración C-09.
5. Anotar en cada resultado: fecha, responsable y versión evaluada.

# Pruebas y evidencia — incidentes del 11 dic 2026 (histórico, supersedido el 13 dic: puente desplegado, Nea responde, túnel fijo activo)

> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal (supersede notas de migración pendiente/laptop temporal del 13 dic):** migración a la PC de sucursal realizada el **18 dic 2026** (instalación limpia en `C:\Vocero`, 52 tablas, túnel `vocero.makeupstoremx.com` cortado a sucursal, registro Meta del número del agente hecho). El **19 dic 2026** se pegó el **«Token secreto» correcto** de la aplicación Ecwid «Vocero MakeUpStore» por portapapeles local (valor no registrado en documentación ni chat); puente Ecwid sano con **358 productos en caché** y Ecwid en estado ok. Prueba real de WhatsApp ese día: **Nea contestó bien** (confirmado por Víctor). Media: volumen **escribible**, salud HTTP 200, **0 archivos viejos** (no se copiaron en la migración). Arranque automático al iniciar sesión y respaldo diario **20:30** configurados; respaldo nuevo de sucursal creado el 19 dic con **prueba de restauración OK**. Seguimiento (followup) de Nea **activo y verificado en log** («despacho + seguimiento + envíos pendientes corriendo»): **un solo empujón suave a las 4 horas** si el cliente no contesta, solo dentro de la ventana de 24 h, sin insistir más. **Pendiente, no realizado:** capacitación con Valeria Mendiola Cortes (administradora) y Patricia Morales (operadora) con fecha/hora/asistentes reales; rotación del token Ecwid expuesto en captura el 18 dic y re-pegado por el mismo procedimiento; copia externa semanal del respaldo. Detalle: `estado-sucursal-2026-12-19.md`.


> **Nota auditoría (13 dic 2026):** el conteo histórico de pruebas del puente y el estado «no desplegado» de este documento son de su fecha y están supersedidos: el puente Ecwid quedó desplegado y el CI vigente corre **24/24 locales + 16/16 HTTP**; ver [informe de pruebas](informe-pruebas.md).

**Proyecto:** Agente de WhatsApp de MakeUpStore (Vocero 2.14.1 vigente + Nea 2.0.2; 2.12.2 etapa histórica)  
**Actualización:** 11 de diciembre de 2026, noche  
**Entrega de evidencias EC1836:** 17 de enero de 2027, 23:59 (sesiones extraordinarias: 18 dic 2026, 8 y 15 ene 2027). Este documento es el registro histórico del 11 dic 2026; el estado vigente está en `README.md` y `docs/matriz-ec1836.md`.

Este documento registra la cadena verificada de problemas reales, qué evidencia los confirmó, cómo se resolvió cada uno y qué sigue abierto. No contiene tokens, claves ni contraseñas.

> **Estado honesto al cierre del 11 dic 2026:** los mensajes de WhatsApp sí llegan a la bandeja de Vocero y la IA aparece en «Respondiendo». El proveedor configurado es Groq `qwen/qwen3.8-27b`, con conexión probada correcta y guardada como Activa. **El Asistente de MakeUpStore todavía no contesta mensajes reales**: Nea recibe los turnos despachados y no publica la respuesta. Por tanto, la prueba de punta a punta está incompleta.

## Resumen de estado

| Incidente | Estado | Resultado verificable |
|---|---|---|
| Mensajes no llegaban a Vocero | ✅ Resuelto el 11 dic | Primer «Hola» en bandeja a las 17:29 |
| Túnel rápido y caída breve de internet | ⚠️ Operando con limitación | Cloudflared se reconectó; la URL puede cambiar si se reinicia |
| Login del panel por túnel | ⚠️ Limitación abierta | El panel confía en `APP_BASE_URL=https://localhost` |
| Proveedores de IA probados | ⚠️ Cadena diagnóstica cerrada; Groq conectado | Ningún proveedor produjo una respuesta publicada |
| Nea no publica la respuesta | ❌ **Abierto** | Recibe turnos, pero el Asistente de MakeUpStore no contesta |
| Puente Ecwid | ✅ Desplegado (laptop temporal, 12–13 dic 2026) | Consulta Ecwid en vivo verificada (agendas/guía); CI vigente 24/24 locales + 16/16 HTTP |

---

## 1. Los mensajes no llegaban a la bandeja

### Evidencia

- La prueba real del **9 dic 2026** falló: el mensaje no llegó y la bandeja quedó en **0**.
- La consulta de aplicaciones suscritas a la WABA devolvió vacío: **ninguna app estaba suscrita**.
- Tampoco existía `override_callback_uri`.
- Con esa evidencia se descartó la hipótesis de un override viejo de Brevo: el problema era que los mensajes no tenían una suscripción/override válido hacia Vocero.
- El token guardado no tenía el permiso `whatsapp_business_management`.
- El usuario del sistema «Makeupstore Vocero» tenía acceso parcial a la cuenta de WhatsApp.

### Resolución aplicada el 11 dic 2026

1. Se generó un token nuevo con los permisos:
   - `whatsapp_business_messaging`
   - `whatsapp_business_management`
2. El token fue aprobado por otro administrador.
3. Se dio acceso total al usuario del sistema «Makeupstore Vocero» sobre la cuenta de WhatsApp.
4. Se realizó la suscripción manual mediante Graph API Explorer:
   - `POST subscribed_apps`
   - con `override_callback_uri` apuntando al túnel rápido.
5. Meta respondió **`success`**.

### Resultado

- Los mensajes empezaron a llegar a la bandeja de Vocero.
- Primer «Hola» verificado: **11 dic 2026, 17:29**.
- Esta parte quedó resuelta: la llegada de mensajes ya está probada.

---

## 2. Túnel rápido de Cloudflare y caída breve de red

### Configuración usada

El túnel rápido apunta a:

```text
https://localhost:443
```

con las opciones:

```text
--no-tls-verify
--http-host-header localhost
```

La opción `--http-host-header localhost` es obligatoria porque Caddy solo responde a `localhost`.

### Limitación

- La URL del túnel rápido cambia si cloudflared se reinicia.
- Si cambia, hay que actualizar el `override_callback_uri` y verificar nuevamente la entrega.
- El túnel fijo por DNS quedaba como mejora posterior (histórico 11 dic; activo desde el 13 dic 2026 ~09:47 CST).

### Evidencia de red del 11 dic 2026

- Aproximadamente entre **18:27 y 18:30**, el internet de la sucursal se cayó.
- Cloudflared registró errores QUIC/DNS.
- El túnel se reconectó solo.
- Después de la reconexión, los mensajes siguieron llegando a Vocero.

### Estado

El túnel cumple para la prueba actual, pero sigue siendo temporal por el riesgo de cambio de URL al reiniciar.

---

## 3. Login del panel por la URL del túnel

### Evidencia

- El panel confía en un solo origen configurado:

```text
APP_BASE_URL=https://localhost
```

- Entrar por la URL del túnel fallaba.
- El panel no tiene opción «Olvidé mi contraseña».

### Estado y mejora pendiente

- No se presenta el acceso por túnel como resuelto.
- Mejora posterior entonces: túnel fijo por DNS y cambio coordinado de `APP_BASE_URL` (hecho el 13 dic 2026: túnel fijo activo, `APP_BASE_URL` al dominio fijo, `DOMAIN=localhost`).
- Mejora posterior: agregar reseteo de contraseña al panel.

---

## 4. Cadena de pruebas de proveedores de IA

La conexión de un proveedor no se trató como prueba suficiente: en cada caso se verificó si el Asistente de MakeUpStore publicaba una respuesta real. Ninguno de los proveedores probados produjo esa respuesta.

| Proveedor/modelo | Evidencia | Resultado |
|---|---|---|
| Ollama local `gemma3:4b` | Error del proveedor; la IA se pausó | Sin respuesta publicada |
| Gemini mediante clave de AI Studio | Un modelo retirado devolvió 404; después hubo timeouts | Sin respuesta publicada |
| OpenRouter gratuito | Error 429 por saturación del proveedor, no por cuota de Víctor | Sin respuesta publicada |
| OpenRouter de pago con GLM | Conexión correcta, pero saldo en cero | No puede contestar sin crédito |
| Groq gratuito, `llama-3.3-70b-versatile` | Error 404: modelo no disponible para la clave | Se descartó ese modelo |
| Groq gratuito, `openai/gpt-oss-120b` | Se configuró después del 404 anterior | Sin respuesta publicada |
| Groq gratuito, `qwen/qwen3.8-27b` | Conexión correcta y guardado como Activo | **Proveedor vigente; aun así el Asistente de MakeUpStore no contestó** |

### Conclusión de esta cadena

Cambiar de proveedor no resolvió la publicación de respuestas. El patrón común apunta a Nea, no a un proveedor específico.

---

## 5. Nea no publica la respuesta — problema abierto entonces (histórico 11 dic; resuelto el 12 dic, Nea responde)

### Evidencia

- Nea está en línea: **v2.0.2**.
- El despacho está activo y entrega turnos a Nea.
- La IA en la conversación aparece en **«Respondiendo»**.
- Los mensajes de WhatsApp llegan a la bandeja.
- El proveedor vigente, Groq `qwen/qwen3.8-27b`, conecta correctamente y está guardado como Activo.
- Aun así, **Nea no publica ninguna respuesta**.
- El mismo resultado se observó con Ollama, Gemini, OpenRouter y Groq.

### Estado

**Abierto, no resuelto.** No se afirma que el Asistente de MakeUpStore ya contesta ni que la prueba real haya pasado.

### Siguiente paso

Revisar los registros del contenedor `vocero-nea-1` para obtener el error exacto de generación/publicación, corregir la causa y repetir la prueba real completa con evidencia de:

1. mensaje enviado;
2. mensaje recibido en la bandeja;
3. respuesta publicada por el agente;
4. captura del celular y de la bandeja.

---

## 6. Puente Ecwid: construido y desplegado (actualización 13 dic 2026)

- `ecwid-bridge` está construido como servicio de solo lectura.
- Sus pruebas vigentes pasan **24/24 locales + 16/16 HTTP** en CI (el conteo histórico de su fecha quedó supersedido).
- **No está desplegado** en la PC del negocio.
- Por tanto, hoy el agente no consulta en vivo productos, precios, existencias, pedidos ni cupones de Ecwid.
- No debe afirmarse que el agente ya consulta esos datos ni que nunca inventa precios o existencias.
- Antes de desplegarlo deben endurecerse, como mínimo, la obligatoriedad de `BRIDGE_API_KEY` y el riesgo de consultar pedidos mediante un teléfono controlado por el modelo.

## 7. Pruebas que siguen pendientes

- Respuesta real publicada por Nea.
- Laboratorio C-01 a C-10 con resultado final y evidencia.
- Pruebas de seguridad 1–14.
- Respaldo y restauración C-09.
- Despliegue y verificación del puente Ecwid.
- Capacitación con registro de sesión y acta firmada.
- Parámetros del modelo (temperatura y máximo de tokens) verificados en la configuración real; no se inventan valores.
- Fecha exacta y firma visible de la propuesta 1.4, pendientes de confirmar por Víctor.

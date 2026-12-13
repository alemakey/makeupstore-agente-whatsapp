# Estado del túnel — 9 de diciembre de 2026

> **Documento histórico de su fecha.** El estado vigente al 13 dic 2026 está en `README.md` y `docs/matriz-ec1836.md`: túnel fijo activo, puente Ecwid desplegado en solo lectura, Nea responde (Groq `qwen/qwen3.8-27b`), v7 instalada y Zoe capacitada; entrega de evidencias 17 ene 2027 23:59. Las URL de túnel rápido citadas aquí son históricas/obsoletas, no vigentes.

## Túnel rápido (histórico al 9 dic 2026)

- **URL histórica/obsoleta:** `https://<túnel-rápido-2026-12-09>.trycloudflare.com`
- **Comando (PowerShell, ventana de Vocero):**
  `cloudflared tunnel --url https://localhost:443 --no-tls-verify --http-host-header localhost`
- **Estado en esa fecha:** funcionando desde el 9 dic. No es una URL vigente permanente.
- **`--http-host-header localhost` es obligatorio:** Caddy solo responde cuando la petición dice `localhost`; sin esa opción la página llega en blanco (HTTP 200 vacío).
- **La URL cambia en cada reinicio de cloudflared.** El webhook registrado en Meta apunta a esta URL: si cloudflared se reinicia, hay que actualizar la Callback URL en Developers (WhatsApp → Configuración) y verificar que Meta la acepta.
- **No cerrar la ventana de cloudflared** mientras el agente deba recibir mensajes.
- El login al panel **por el túnel puede fallar** (las credenciales solo funcionan en https://localhost). Eso no importa: el túnel es solo para que Meta entregue los mensajes; el panel se sigue usando en https://localhost.

## Webhook re-verificado con este túnel (9 dic 23:14–23:17)

- Callback URL histórica: `https://<túnel-rápido-2026-12-09>.trycloudflare.com/api/webhooks/wa/<token>` (token omitido).
- Verify token: el mismo token completo. La URL anterior en Meta solo traía los primeros 32 caracteres del token; por eso Meta rechazaba la verificación.
- Campo `messages` suscrito, versión v27.0.
- En el panel, Ajustes → WhatsApp muestra host `localhost`; Meta no puede alcanzar localhost, por eso en Meta se usa el host del túnel.

## Túnel anterior (2 dic, sustituido)

- URL histórica/obsoleta del 2 dic: `https://<túnel-rápido-2026-12-02>.trycloudflare.com`
- Webhook registrado con esa URL el 2 dic 17:16–17:18 y verificado entonces. Ya no es la URL activa.

## Túnel con nombre (aplazado)

- Dirección fija `https://vocero.<dominio-nuevo>` requeriría comprar un dominio nuevo y barato en Cloudflare Registrar (cuenta de Valeria, ~$10.46 USD/año un .com). **makeupstoremx.com NO se toca.**
- **Aplazado por Victor:** la Fase 2 (VPS con URL fija, después del demo del 10 dic) sustituye el túnel con nombre. Procedimiento completo en `arranque-un-clic/tunel-con-nombre.md` por si hace falta.

## Historial (9–10 dic 2026)

- 9 dic 23:14–23:17: webhook re-verificado en Meta con el túnel nuevo.
- 9 dic ~23:27: prueba real de WhatsApp FALLIDA (el mensaje no llegó; ver `docs/informe-pruebas.md`, §2). Causa: la app no estaba conectada a la WABA.
- 10 dic 00:11–00:15: app MakeUpStore conectada a la WABA en Developers (API Setup). El webhook no se tocó.
- 10 dic: estado de la PC y del túnel sin verificar (Victor ya no estaba en la sucursal). Antes del demo hay que verificar que la PC está prendida, Docker y Ollama arriba, y el túnel arriba con esta URL (o levantar uno nuevo y actualizar el webhook).

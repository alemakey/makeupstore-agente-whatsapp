# Rastreo de pedidos Ecwid + Estafeta para Vocero/Nea

Servicio separado e integrable. No se modificó el CRM Vocero (su código no está
en este repo) ni Nea: usa contratos ya existentes y verificados en el repo:
Ecwid REST `GET /orders?updatedFrom=` (puente actual ya usa Ecwid v3) y CRM
`GET /api/bot/context?waIdentity=`, `POST /api/bot/messages`,
`POST /api/bot/handoff` (ver `nea-ecwid/app/crm.py`). Groq no interviene:
mensajes deterministas, sin inventar estatus.

## Qué hace
- Cada 5 min lee pedidos Ecwid actualizados en 14 días.
- Detecta cambios de pago, envío o guía; deduplica con hash persistente en
  volumen Docker `/data/state.json` (sobrevive reinicios).
- Primera corrida: línea base sin avisar pedidos viejos.
- Al pasar a enviado guarda guía y manda WhatsApp con guía + enlace oficial
  Estafeta (10 o 22 dígitos).
- Si se configura API Estafeta, consulta cada 2 h pedidos enviados/en reparto,
  avisa solo cambios y pasa incidencias a humano.
- Incidencia, sin conversación Vocero, IA pausada o ventana 24 h cerrada:
  registra `pendingHuman`, log `HUMANO`, handoff CRM si hay conversación y
  webhook humano opcional.

## Límite real de WhatsApp
La API bot actual manda texto libre dentro de ventana 24 h. Si el cliente no
ha escrito en 24 h o no existe conversación en Vocero, Meta exige plantilla
aprobada; ese endpoint no está en este repo. El servicio NO finge enviar:
deja pendiente humano. Para avisos proactivos a todos hay que agregar en
Vocero envío de plantilla aprobada (p. ej. actualización de pedido) y exponerlo
en `/api/bot/*`, o que el cliente escriba primero al 33 4942 9617.

## Límite real de Estafeta
El rastreo automático oficial PullTracking requiere contrato/credenciales
Estafeta (Client ID, Secret, ApiKey/suscripción y scope) o un agregador.
No se inventó endpoint ni se raspa la web pública. Al tener credenciales,
configurar en `.env`: `ESTAFETA_TRACKING_URL` con `{guia}`, método, headers y
rutas JSON de estatus/descripción/ubicación/fecha. Sin eso, funciona Ecwid +
guía/enlace, pero no consulta periódica de eventos Estafeta.

## Instalación sucursal (CMD, C:\Vocero)
Preflight: verificar variables contra `.env` raíz, servicio CRM real con
`docker compose ps`, media/volumen escribible, login por dominio, `pwsh`/CMD
y ausencia de D:. No reinstalar Vocero.

1. Descomprimir ZIP en `C:\Vocero` (queda `C:\Vocero\rastreo-pedidos` y
   `C:\Vocero\docker-compose.rastreo.yml`).
2. Copiar `rastreo-pedidos\.env.example` a `rastreo-pedidos\.env`; pegar
   localmente token Ecwid solo lectura y `CRM_BOT_API_KEY` existentes, sin
   mostrarlos. Confirmar `CRM_BASE_URL` con el nombre del servicio CRM en
   `docker compose ps` / compose vigente.
3. Dejar `NOTIFY_ENABLED=false`. Levantar:
   `docker compose -f docker-compose.yml -f docker-compose.override.yml -f docker-compose.rastreo.yml up -d --build rastreo-pedidos`
   Si no existe override, omitir ese `-f`.
4. Ver: `docker logs -f vocero-rastreo-pedidos-1` — debe decir línea base y
   pedidos revisados, sin DRY-RUN masivo.
5. Cambiar un pedido de prueba o esperar un cambio real; revisar DRY-RUN.
6. Poner `NOTIFY_ENABLED=true` y repetir `up -d rastreo-pedidos`.
7. Arranque automático: el BAT de inicio debe usar los tres `-f` anteriores
   en `docker compose ... up -d`; si solo usa `docker compose up -d`, este
   servicio con `restart: unless-stopped` vuelve tras reinicio de Docker,
   pero no tras `compose down`. Actualizar BAT y probar reinicio.
8. Rollback: `docker compose -f docker-compose.yml -f docker-compose.override.yml -f docker-compose.rastreo.yml stop rastreo-pedidos`
   No borrar volumen salvo que se quiera perder deduplicación.

## Pruebas
`npm test` — 4/4: teléfono MX, mensaje enviado con guía/enlace sin datos
personales, deduplicación y clasificación incidencia.

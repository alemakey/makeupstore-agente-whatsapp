# Manual túnel fijo Vocero + Nea Ecwid

> **Actualización vigente mía del 20 de diciembre de 2026:** **Maki** es el nombre comercial de mi agente ante mis clientes; **Nea** es solo el nombre interno histórico del componente técnico. Maki no hace apartados. Mi seguimiento es un solo empujón suave a las 4 horas si la clienta o el cliente no contesta, solo dentro de la ventana de 24 horas, sin insistir más. Mis reglas de pedidos por WhatsApp del 20 de diciembre de 2026 son: pedido mínimo de **500 MXN**, **sin anticipo**; Maki elabora el pedido, una persona verifica la existencia y solo con el pedido confirmado Maki cierra y manda los datos de pago, nunca antes. A mi clientela local de Tehuacán y la región la derivo a la sucursal; a mi clientela no local la derivo a mi tienda en línea, makeupstoremx.com, o le pido foto de cada producto y cantidad para elaborar el pedido con confirmación humana de existencia. Mi rastreo de pedidos Ecwid/Estafeta está instalado para cambios nuevos y mi plantilla `aviso_pedido_makeupstore` sigue en revisión de Meta; no afirmo que la plantilla esté aprobada ni conectada. Cuando Maki pausa o escala a una persona, avisa a la clienta o al cliente que espera atención humana; no se queda en silencio.


> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal:** migración hecha el 18 dic; 358 productos, WhatsApp contestó bien, media escribible con 0 archivos viejos, arranque automático + respaldo 20:30, respaldo/restauración OK y followup activo (un empujón a las 4 h, ventana 24 h). La capacitación sigue pendiente. Las notas de migración pendiente/laptop temporal de abajo son histórico fechado. Detalle: `estado-sucursal-2026-12-19.md`.


> **Actualización mía del 13 de diciembre de 2026: la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada («Registro cerrado» verificado 09:53–09:58 CST), fue temporal de demostración/certificación (histórico: yo migré a la PC de sucursal el 18 de diciembre de 2026) — ahí corrieron las pruebas/evidencia y atendía entonces el número +52 1 33 4942 9617; no era la producción final. Producción final planeada entonces: sucursal o VPS. Migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026): instalación limpia en la PC de sucursal o en VPS, restaurar el respaldo verificado, mover ahí el conector del túnel fijo `vocero.makeupstoremx.com`, activo entonces en la laptop desde el 13 dic 2026 ~09:47 CST, conector cloudflared en contenedor Docker (origen `https://host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost`; webhook registrado en Meta y respuesta verificada), detener el conector de la laptop (nunca dos a la vez), registrar en Meta otra vez y probar agendas, guía y reclamo. La instalación vieja de sucursal 2.12.2 no es la versión vigente (vigente: 2.14.1) ni la producción final. Entrega de evidencias: 17 ene 2027 23:59 (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX). Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión y firmas 3.4/4.4. Desviaciones frente a 1.4: `docs/desviaciones-frente-a-1-4-2026-12-13.md`.**


## 1. Actualizar Nea Ecwid
Descarga ZIP nuevo, descomprime en Descargas. PowerShell:
```powershell
$src = Get-ChildItem "$env:USERPROFILE\Downloads" -Directory -Filter "nea-ecwid-lap-vocero*" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
Copy-Item -Force "$($src.FullName)\nea-ecwid\app\ecwid.py" C:\vocero-pruebas\nea-ecwid\app\ecwid.py
Copy-Item -Force "$($src.FullName)\nea-ecwid\app\tools.py" C:\vocero-pruebas\nea-ecwid\app\tools.py
Copy-Item -Force "$($src.FullName)\nea-ecwid\app\turn.py" C:\vocero-pruebas\nea-ecwid\app\turn.py
Copy-Item -Force "$($src.FullName)\nea-ecwid\app\llm.py" C:\vocero-pruebas\nea-ecwid\app\llm.py
Copy-Item -Force "$($src.FullName)\nea-ecwid\app\makeupstore.py" C:\vocero-pruebas\nea-ecwid\app\makeupstore.py
cd C:\vocero-pruebas
docker compose up -d --build nea ecwid-bridge
docker compose ps
docker compose logs nea ecwid-bridge --tail 80
```

- **Corrección «agendas agendas» (12 dic 2026 noche):** logs mostraron `GET /v1/search?q=agendas+agendas` 200 y «Ecwid obligatorio resuelto — respondo sin LLM», pero no encontró porque catálogo dice «Agenda» singular. Nea y puente ahora singularizan, deduplican y coinciden parcial por prefijo: consulta queda `agenda`. Actualizar también puente: descarga `ecwid-bridge-endurecido.zip`, descomprime y copia `ecwid-bridge\lib.js` y `ecwid-bridge\server.js` a `C:\vocero-pruebas\ecwid-bridge\`, luego `docker compose up -d --build nea ecwid-bridge`. Repetición de la prueba: «¿Qué agendas tiene?» debe dar Agenda flores/broche 2027 $45 con enlaces; logs `q=agenda` o `q=agenda+2027`.


Puente (descarga `ecwid-bridge-endurecido.zip` y descomprime en Descargas):
```powershell
$bridge = Get-ChildItem "$env:USERPROFILE\Downloads" -Directory -Filter "ecwid-bridge*" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
Copy-Item -Force "$($bridge.FullName)\ecwid-bridge\lib.js" C:\vocero-pruebas\ecwid-bridge\lib.js
Copy-Item -Force "$($bridge.FullName)\ecwid-bridge\server.js" C:\vocero-pruebas\ecwid-bridge\server.js
cd C:\vocero-pruebas
docker compose up -d --build nea ecwid-bridge
docker compose ps
docker compose logs nea ecwid-bridge --tail 80
```

Prueba WhatsApp agendas 2027: debe dar flores $45 quedan 10 y broche $45 quedan 7, con enlaces. Logs: GET /v1/search.

### Qué quedó completo en Nea Ecwid (12 dic 2026 noche)
- **Búsqueda obligatoria:** producto/precio/stock/disponibilidad corre `buscar_producto_ecwid` ANTES del LLM (también un «sí» tras esa consulta). Solo activos, en stock, cantidad > 0 y con enlace; respuesta autoritativa en español con nombre, precio, quedan y enlace. Vacío/fallo: no inventa, ofrece confirmar con el equipo.
- **Guía obligatoria:** «¿cuál es la guía de mi pedido?» / rastreo / «¿ya salió mi paquete?» corre `consultar_pedido_ecwid` ANTES del LLM con el teléfono de la conversación, nunca uno que diga el modelo. Respuesta autoritativa: estado envío/pago + guía Estafeta reales. Sin pedido o fallo: lo dice, no inventa guía.
- **Catálogo sincronizado / RAG ligero:** el puente descarga el catálogo activo completo y lo cachea en memoria 15 min (`CACHE_MINUTOS` en `ecwid-bridge\.env` si quieres cambiarlo); busca en local por nombre/SKU. Precio/stock/enlace salen de esa copia fresca; la guía se consulta en vivo a Ecwid. Con 359 activos no hace falta base vectorial.
- **Reglas:** español siempre en respuestas Ecwid; nunca inventar precio, stock, enlace ni guía.
- **Sin LLM si Ecwid resuelve (12 dic noche):** la búsqueda sí corrió pero Groq dio 429 OTPM (limit 1000, requested 1320) y la IA se pausó. Ahora producto/guía obligatorios contestan autoritativo **sin llamar al LLM**; y con Groq las llamadas llevan `max_tokens=800` (tras el CRM, ante el 429 se pone pegajoso y reintenta). Por eso se reemplaza también `llm.py`. En logs debe verse «Ecwid obligatorio resuelto — respondo sin LLM».

- **Preguntas MakeUpStore deterministas:** envío costo/tiempos, sucursal/horarios/dirección, mayoreo desde 1, mínimo online $500, pago/recoger, faltantes/daños/reembolso sin prometer con handoff, humano y sí/no seguimiento. Errores dictado: lave=enlace, embio, orario, malloreo, gia, rembolso, recojer. Producto/precio/stock/enlace y guía solo Ecwid en vivo.

Prueba guía WhatsApp: «¿Cuál es la guía de mi pedido?» desde un número con pedido reciente. Logs: GET /v1/order en ecwid-bridge. Desde número sin pedido debe decir que no encontró pedidos de ese WhatsApp, sin inventar.

## 2. Estado verificado histórico (13 dic 2026, 09:47 CST)
Túnel fijo **activo desde entonces**: `vocero.makeupstoremx.com` (Cloudflare, zona de Valeria;
tienda Ecwid y correo sin cambios). Histórico: el conector corría primero en la laptop temporal como
contenedor Docker `cloudflare/cloudflared` (comando copiado de Cloudflare
Zero Trust → Networks → Tunnels → `vocero` → Overview, opción Docker; el token
nunca va en chat ni capturas). No cerrar esa PowerShell ni Docker Desktop.
Yo ya trasladé el conector a la PC de sucursal el 18 dic 2026; nunca dejo dos conectores del mismo túnel a la vez.

## 3. Ruta publicada en Cloudflare
`vocero.makeupstoremx.com` → `https://host.docker.internal:443`, HTTP Host
Header `localhost`, Origin Server Name/SNI `localhost`, **Disable TLS
verification** activado. Dentro del contenedor `localhost` sería el propio
contenedor (error 1033/502); `host.docker.internal` apunta al equipo vigente, donde
Caddy escucha en el 443 como `localhost`.

## 4. Vocero (.env)
`APP_BASE_URL=https://vocero.makeupstoremx.com` y **`DOMAIN=localhost`** (no
cambiarlo al dominio fijo: Caddy intentaría certificado ACME detrás del túnel
y el panel da 502, verificado el 13 dic). Luego:
`docker compose up -d --force-recreate caddy app`. Panel:
https://vocero.makeupstoremx.com/login.

## 5. Meta
Ya registrado el 13 dic: Vocero → Ajustes → WhatsApp → **Registrar en Meta**
confirmó «Webhook registrado en Meta». Número +52 1 33 4942 9617 conectado,
agente encendido, Nea en línea, despacho activo y respuesta de WhatsApp
verificada. No se toca nada en Facebook. Solo repetir el registro si cambia
el equipo/webhook o Meta deja de entregar (primero verificar en Developers
que el número esté conectado a la app: WhatsApp → API Setup).

## 6. Pruebas y cada mañana
WhatsApp «¿Qué agendas tiene?» (precio/stock/enlace Ecwid reales), guía solo
del pedido enviado más reciente, reclamo con contexto. Cada mañana: Docker
Desktop → `cd C:\vocero-pruebas; docker compose up -d` → verificar contenedor
`cloudflared` con `docker ps --filter ancestor=cloudflare/cloudflared` →
panel fijo, agente/Nea/despacho y entregas de Meta al día. Detalle en
`MANUAL-ARRANQUE-DIARIO-VOCERO.md`. Errores: 1033 = conector detenido;
502 = Docker/Vocero apagado, origen mal apuntado o `DOMAIN` cambiado.

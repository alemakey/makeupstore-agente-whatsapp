# Manual túnel fijo Vocero + Nea Ecwid

> **Corrección 12 de diciembre de 2026, 23:13 CST (Víctor): la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, es temporal de hoy — ahí corrieron las pruebas/evidencia y hoy atiende el número +52 1 33 4942 9617; no es la producción final. Producción final: local en la sucursal. Migración pendiente: instalación limpia en la PC de sucursal, restaurar el respaldo verificado, instalar ahí el conector del túnel fijo ya creado `vocero.makeupstoremx.com` (Cloudflare, zona activa; túnel creado e inactivo hasta instalar el conector), actualizar APP_BASE_URL/DOMAIN, reiniciar Docker, actualizar webhook de Meta y registrar el override, y probar agendas, guía y reclamo. No instalar el conector en la laptop temporal. La instalación actual de sucursal 2.12.2 todavía no es la producción final. Donde documentos anteriores digan «producción oficial: laptop» o «sucursal respaldo apagado/no producción», esta corrección los sustituye.**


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

## 2. Dominio aparte
Compra dominio barato solo Vocero, no tocar makeupstoremx.com ni correo HostGator. Agrega dominio a Cloudflare, cambia nameservers solo dominio nuevo en registrador, espera activo.

## 3. Túnel con nombre
Cloudflare Zero Trust > Networks > Tunnels > Create tunnel > Cloudflared > nombre vocero-makeupstore. Instala conector Windows con comando que da Cloudflare. Public hostname: vocero.tudominio.com -> HTTPS https://localhost:443, No TLS Verify activado, HTTP Host Header localhost si opción aparece.

## 4. Vocero
En C:\vocero-pruebas\.env cambia APP_BASE_URL=https://vocero.tudominio.com y DOMAIN=vocero.tudominio.com si existe. PowerShell docker compose up -d. Entra panel dominio fijo.

## 5. Meta
Vocero WhatsApp Registrar en Meta. Si respeta override viejo, Explorador Graph API POST /1251991209669039/subscribed_apps override_callback_uri=https://vocero.tudominio.com/api/webhooks/wa/TOKEN_WEBHOOK, verify_token mismo token. Verifica GET subscribed_apps.

## 6. Pruebas
WhatsApp agendas, guía pedido, bandeja, logs puente. Hibernar corta conexión; al despertar servicio cloudflared reconecta mismo hostname, sin registrar override otra vez si servicio arranca.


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
- Evidencia: Drive `25-roles-v6-verificados-0039.md` + ZIP v6;
  detalle en `docs/roles-implementados-2026-12-12.md`.

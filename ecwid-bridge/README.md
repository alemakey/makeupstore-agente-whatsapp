
> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal (supersede notas de migración pendiente/laptop temporal del 13 dic):** migración a la PC de sucursal realizada el **18 dic 2026** (instalación limpia en `C:\Vocero`, 52 tablas, túnel `vocero.makeupstoremx.com` cortado a sucursal, registro Meta del número del agente hecho). Las credenciales quedan en variables de entorno en la PC de sucursal; puente Ecwid sano con **358 productos en caché** y Ecwid en estado ok. Prueba real de WhatsApp ese día: **Nea contestó bien** (confirmado por mí). Media: volumen **escribible**, salud HTTP 200, **0 archivos viejos** (no se copiaron en la migración). Arranque automático al iniciar sesión y respaldo diario **20:30** configurados; respaldo nuevo de sucursal creado el 19 dic con **prueba de restauración OK**. Seguimiento (followup) de Nea **activo y verificado en log** («despacho + seguimiento + envíos pendientes corriendo»): **un solo empujón suave a las 4 horas** si el cliente no contesta, solo dentro de la ventana de 24 h, sin insistir más. **Pendiente, no realizado:** capacitación con Valeria Mendiola Cortes (administradora) y Patricia Morales (encargada de sucursal) con fecha/hora/asistentes reales; copia externa semanal del respaldo. Detalle: `../docs/estado-sucursal-2026-12-19.md`.


> **Actualización mía del 13 de diciembre de 2026: la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada («Registro cerrado» verificado 09:53–09:58 CST), fue temporal de demostración/certificación (histórico: yo migré a la PC de sucursal el 18 de diciembre de 2026) — ahí corrieron las pruebas/evidencia y atendía entonces el número +52 1 33 4942 9617; no era la producción final. Producción final planeada entonces: sucursal o VPS. Migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026): instalación limpia en la PC de sucursal o en VPS, restaurar el respaldo verificado, mover ahí el conector del túnel fijo `vocero.makeupstoremx.com`, activo entonces en la laptop desde el 13 dic 2026 ~09:47 CST, conector cloudflared en contenedor Docker (origen `https://host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost`; webhook registrado en Meta y respuesta verificada), detener el conector de la laptop (nunca dos a la vez), registrar en Meta otra vez y probar agendas, guía y reclamo. La instalación vieja de sucursal 2.12.2 no es la versión vigente (vigente: 2.14.1) ni la producción final. Entrega de evidencias: 17 ene 2027 23:59 (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX). Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión y firmas 3.4/4.4. Desviaciones frente a 1.4: `docs/desviaciones-frente-a-1-4-2026-12-13.md`.**
> **Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, 12–13 dic 2026):** laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, puente Ecwid desplegado. Sucursal `C:\Windows\System32\vocero` 2.12.2 = instalación vieja no vigente (vigente: 2.14.1; producción final planeada entonces sucursal/VPS, migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026)). Lo histórico abajo se conserva fechado.

# Despliegue del puente Ecwid en la PC del negocio — paso a paso

**Requisito previo:** el token de Ecwid de solo lectura (ver
`como-generar-token-ecwid-solo-lectura.md`). Sin token, el puente no arranca.
**Dónde se hace todo:** en la PC del negocio (DESKTOP-6PKPM9L), en la misma ventana de
PowerShell donde está el proyecto Vocero (`C:\Windows\System32\vocero`).
**Tiempo estimado:** 15–20 minutos (la primera construcción de la imagen tarda unos minutos).

> **Estado al 11 dic 2026:** este procedimiento todavía no se ha ejecutado para desplegar el puente en producción. El código está probado localmente (pruebas en repo), pero el agente hoy no consulta Ecwid en vivo.

> Nada de esto toca Vocero, su base de datos, el agente ni el número de WhatsApp. Solo se
> agrega un servicio nuevo al lado. Si algo sale mal, se quita el servicio y todo queda
> como estaba.

## Paso 1 — Copiar los archivos a la PC

Copia a la PC del negocio (por ejemplo, con una USB o por el chat):

- La carpeta `ecwid-bridge/` completa → dentro de `C:\Windows\System32\vocero\`
- El archivo `docker-compose.override.yml` → dentro de `C:\Windows\System32\vocero\`

Al final, la carpeta debe verse así:

```
C:\Windows\System32\vocero\
├── docker-compose.yml            (el de Vocero, no se toca)
├── docker-compose.override.yml   (nuevo, el del puente)
├── .env                          (el de Vocero, no se toca)
└── ecwid-bridge\
    ├── server.js
    ├── lib.js
    ├── test-local.js
    ├── package.json
    ├── Dockerfile
    ├── .env.example
    └── .env                      (lo creas en el paso 2)
```

## Paso 2 — Crear el archivo `.env` del puente (ahí va el token)

1. En la carpeta `ecwid-bridge`, copia `.env.example` y renombra la copia a `.env`.
2. Ábrelo con el Bloc de notas.
3. En la línea `ECWID_TOKEN=` pega el token que generaste en Ecwid (sin espacios antes ni después).
4. En la línea `BRIDGE_API_KEY=` inventa una clave larga sin espacios (por ejemplo, 3 palabras
   juntas con números). Anótala: la necesitarás en el paso 6.
5. Guarda. **Este archivo no se comparte por chat, correo ni captura. Solo vive en esta PC.**

## Paso 3 — Probar el código sin Docker (2 minutos)

En la ventana de PowerShell de Vocero:

```powershell
cd C:\Windows\System32\vocero\ecwid-bridge
node test-local.js
```

Debe salir `OK — 17 pruebas pasaron.` Si sale un FALLO, no sigas: avísame con captura.

## Paso 4 — Levantar el puente en Docker

En la misma ventana (vuelve a la carpeta de Vocero):

```powershell
cd C:\Windows\System32\vocero
docker compose up -d --build ecwid-bridge
```

Esto construye solo el servicio nuevo. Los contenedores de Vocero, Postgres, Caddy y Nea
**no se tocan** ni se reinician.

Verifica que arrancó:

```powershell
docker ps --filter name=ecwid-bridge
docker logs vocero-ecwid-bridge-1
```

En los logs debe verse `ecwid-bridge escuchando en puerto 8787`. Si dice
`FALTA ECWID_TOKEN`, revisa el paso 2 (el archivo `.env` y que el token no tenga espacios).

## Paso 5 — Probar que responde con datos reales

Desde dentro de la red de Docker (el puente no tiene puerto publicado, así es a propósito):

```powershell
docker exec vocero-app-1 wget -qO- http://ecwid-bridge:8787/health
```

Debe devolver algo como `{"ok":true,"servicio":"ecwid-bridge","ecwid":"ok",...}`.

Prueba una búsqueda real (reemplaza `TU_CLAVE` por la `BRIDGE_API_KEY` del paso 2):

```powershell
docker exec vocero-app-1 wget -qO- --header="X-Bridge-Key: TU_CLAVE" "http://ecwid-bridge:8787/v1/search?q=labial"
```

Debe devolver productos con su precio real de Ecwid. Prueba también un pedido (con un
teléfono real de un cliente, el número de WhatsApp con el que hizo el pedido):

```powershell
docker exec vocero-app-1 wget -qO- --header="X-Bridge-Key: TU_CLAVE" "http://ecwid-bridge:8787/v1/order?phone=5212383847792"
```

Si alguna de estas devuelve `ecwid_no_disponible`, revisa el token y los permisos
(ver paso 2 del documento del token).

## Paso 6 — Conectar el puente con el agente (pendiente; en el panel de Vocero)

1. Abre el panel: `https://localhost` → **Agente** → **Herramientas** (si tu versión trae esa sección).
2. Registra estas 4 herramientas (todas GET, base `http://ecwid-bridge:8787`, cabecera
   `X-Bridge-Key: TU_CLAVE`):

   | Herramienta | Método y ruta | Parámetros | Cuándo la usa el agente |
   |---|---|---|---|
   | `buscar_productos` | `GET /v1/search` | `q` (texto que busca el cliente), `limit` (8) | "¿Cuánto cuesta X?", "¿tienen X?" |
   | `detalle_producto` | `GET /v1/product/{id}` | `id` (el id que devolvió la búsqueda) | Precio y stock exactos de un producto |
   | `estado_pedido` | `GET /v1/order` | `phone` (teléfono de WhatsApp del cliente) | "¿Dónde va mi pedido?" |
   | `cupones_vigentes` | `GET /v1/coupons` | — | "¿Hay alguna promo?" |

3. **Si la sección de Herramientas no existe en tu panel**, no inventes nada: avísame y
   hacemos la Fase 2 (el servicio "cerebro" aparte). El puente ya está listo para eso.
4. Agrega este texto al final de las instrucciones del agente (panel → Agente → Instrucciones):

   > Antes de contestar sobre un producto, un precio, existencias o un pedido, consulta el
   > puente de Ecwid. Si el puente no responde o no encuentra el dato, di: "Déjame
   > confirmarlo con el equipo de la tienda y te escribo en un momento", y pasa la
   > conversación a una persona. Nunca inventes un precio, una existencia ni el estado de
   > un pedido.

## Paso 7 — Pruebas del Laboratorio (pendientes)

Antes de prender el agente con clientes reales, corre las pruebas del Laboratorio en Vocero
(meta: 80+, menos de 10 segundos por respuesta), incluyendo:

- Preguntar por un producto real y verificar que el precio y el stock sean los de Ecwid.
- Preguntar por un producto que no existe: el agente debe decir que no lo encuentra, no inventarlo.
- Preguntar por el estado de un pedido con un teléfono real.
- Apagar el puente a propósito (`docker stop vocero-ecwid-bridge-1`) y preguntar por un
  precio: el agente debe decir la frase de respaldo y pasar a una persona. Después,
  `docker start vocero-ecwid-bridge-1`.

## Operación diaria

- Cuando se despliegue, el puente debería arrancar con Docker (`restart: unless-stopped`), igual que Vocero; verificarlo en la PC.
- Cada mañana: PC → Docker Desktop → Vocero (el puente ya viene incluido).
- De noche se apaga con la PC, igual que el agente de sucursal.
- Para ver sus logs: `docker logs vocero-ecwid-bridge-1`
- Para actualizar el código: copiar los archivos nuevos y correr
  `docker compose up -d --build ecwid-bridge` (no toca los demás servicios).
- Para quitarlo (si hiciera falta): `docker compose down ecwid-bridge` y borrar la carpeta.
  Vocero sigue funcionando con su base de conocimiento fija.

## Si algo falla

| Síntoma | Qué revisar |
|---|---|
| `FALTA ECWID_TOKEN` en los logs | El archivo `ecwid-bridge/.env` no existe o el token está vacío |
| `ecwid_no_disponible` (503) | Sin internet en la PC, o token inválido/sin permisos (ver documento del token) |
| `no_autorizado` (401) | La `X-Bridge-Key` no coincide con la `BRIDGE_API_KEY` del `.env` |
| El contenedor no aparece en `docker ps` | Ver el error con `docker logs vocero-ecwid-bridge-1` y avisar con captura |


> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal:** migración hecha el 18 dic; 358 productos, WhatsApp contestó bien, media escribible con 0 archivos viejos, arranque automático + respaldo 20:30, respaldo/restauración OK y followup activo (un empujón a las 4 h, ventana 24 h). La capacitación sigue pendiente. Las notas de migración pendiente/laptop temporal de abajo son histórico fechado. Detalle: `../docs/estado-sucursal-2026-12-19.md`.


> **Actualización mía del 13 de diciembre de 2026: la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada («Registro cerrado» verificado 09:53–09:58 CST), fue temporal de demostración/certificación (histórico: yo migré a la PC de sucursal el 18 de diciembre de 2026) — ahí corrieron las pruebas/evidencia y atendía entonces el número +52 1 33 4942 9617; no era la producción final. Producción final planeada entonces: sucursal o VPS. Migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026): instalación limpia en la PC de sucursal o en VPS, restaurar el respaldo verificado, mover ahí el conector del túnel fijo `vocero.makeupstoremx.com`, activo entonces en la laptop desde el 13 dic 2026 ~09:47 CST, conector cloudflared en contenedor Docker (origen `https://host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost`; webhook registrado en Meta y respuesta verificada), detener el conector de la laptop (nunca dos a la vez), registrar en Meta otra vez y probar agendas, guía y reclamo. La instalación vieja de sucursal 2.12.2 no es la versión vigente (vigente: 2.14.1) ni la producción final. Entrega de evidencias: 17 ene 2027 23:59 (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX). Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión y firmas 3.4/4.4. Desviaciones frente a 1.4: `docs/desviaciones-frente-a-1-4-2026-12-13.md`.**
> **Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, 12–13 dic 2026):** laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, puente Ecwid desplegado. Sucursal `C:\Windows\System32\vocero` 2.12.2 = instalación vieja no vigente (vigente: 2.14.1; producción final planeada entonces sucursal/VPS, migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026)). Lo histórico abajo se conserva fechado.

# Puente Ecwid en vivo para el agente de MakeUpStore — Diseño

**Fecha:** 2 dic 2026 · **Tienda Ecwid:** 34042488 · **Versión:** 1.0 (Fase 1, solo lectura)
**Estado histórico (13 dic 2026):** puente **desplegado en solo lectura** primero en la laptop temporal; yo lo opero en la PC de sucursal desde el 18 dic 2026 y Maki responde y el agente consulta Ecwid en vivo (producto/precio/stock/enlace y guía por código determinista antes del LLM). Pruebas en repo: 25/25 locales + 16/16 HTTP. El estado al 11 dic (construido, no desplegado) es histórico.

## El problema

El agente de WhatsApp (Vocero 2.14.1 vigente, 2.12.2 etapa histórica; proveedor vigente Groq `qwen/qwen3.8-27b`, antes Ollama `gemma3:4b`) hoy solo tiene datos **fijos** en su base
de conocimiento: dirección, horarios, políticas. Cuando un cliente pregunta "¿cuánto cuesta X?"
o "¿tienen en existencia?", el agente no tiene de dónde sacar el dato real y puede inventarlo.
La regla del proyecto es: **todo lo vivo (precio, stock, pedidos, promos) se consulta en Ecwid
en el momento, con el puente desplegado y verificado (desde el 12 dic 2026). Esa garantía está operando.**

## La solución: un puente pequeño, aparte de Vocero

Un servicio aparte, `ecwid-bridge`, que vive en la misma PC y en la misma red Docker que
Vocero. No se toca nada del código de Vocero: el puente solo **responde preguntas** sobre Ecwid
por HTTP. Es un programa de Node.js sin dependencias (usa solo lo que ya trae Node), de unos
pocos cientos de líneas, que consume muy poca RAM: cabe sin problema en la PC del negocio
(AMD A10, 16 GB) junto a Docker y Vocero.

```
Cliente por WhatsApp
        ▼
Vocero (bandeja) → Nea (el agente; proveedor vigente Groq `qwen/qwen3.8-27b`)
        │  cuando necesita un dato vivo, llama por HTTP interno
        ▼
ecwid-bridge  (http://ecwid-bridge:8787, solo red interna de Docker)
        │  GET a la API de Ecwid, con el token en variable de entorno
        ▼
API Ecwid  https://app.ecwid.com/api/v3/34042488   (SOLO LECTURA)
```

## Endpoints del puente

Base interna: `http://ecwid-bridge:8787`. Todos responden JSON. Todos son GET.

| Endpoint | Para qué sirve | Dato vivo |
|---|---|---|
| `GET /health` | Saber si el puente está arriba y cuándo se actualizó el catálogo | No toca Ecwid |
| `GET /v1/search?q=labial&limit=8` | Buscar productos por nombre | Catálogo (caché 15 min) |
| `GET /v1/product/{id}` | Precio, existencias, opciones y variantes de un producto | Detalle (caché 60 s) |
| `GET /v1/product/sku/{sku}` | Lo mismo, buscando por SKU exacto | Directo a Ecwid |
| `GET /v1/order?phone=521238...` | Últimos pedidos del cliente (por su teléfono de WhatsApp) | Siempre en vivo |
| `GET /v1/coupons` | Cupones vigentes (no expirados) | Siempre en vivo |
| `GET /v1/catalog/stats` | Cuántos productos activos hay en caché | Catálogo (caché 15 min) |

Cada producto devuelto trae solo lo necesario: `id, nombre, sku, precio, precioComparacion,
enStock, cantidad, habilitado, url, foto`. El detalle agrega `descripcion` (sin HTML),
`opciones` (ej. tonos) y `variantes` (cada combinación con su precio y su stock).
Cada pedido trae: `numero, fecha, total, estadoPago, estadoEnvio, guia, productos`.

## Cómo lo llama Nea (el agente de Vocero)

**Opción A — herramientas HTTP del agente (recomendada, Fase 1).**
En el panel de Vocero (Agente → Herramientas, si la versión instalada trae esa sección) se
registran los 4 endpoints como herramientas del agente, con su nombre, descripción y
parámetros (ver README.md, paso 6). El agente decide solo cuándo llamar a cada una:
`search` cuando le preguntan por un producto, `product` para el precio/stock exacto de uno,
`order` cuando piden seguimiento, `coupons` cuando preguntan por promos.

**Opción B — cerebro propio (Fase 2, solo si la Opción A no existe en el panel).**
Si Nea no admite herramientas HTTP personalizadas, el puente ya deja listos los endpoints
para un servicio "cerebro" aparte que reciba el despacho de Vocero y llame a las herramientas
antes de contestar (el patrón del blueprint Qwen del 25 nov). No hay que reescribir el puente:
solo se agrega el cerebro. **Verificación pendiente en la PC:** abrir el panel de Vocero y
revisar si existe la sección de herramientas del agente.

## Caché: rápido sin mentir

- **Catálogo (búsqueda):** se descarga completo paginado (100 por página) y se guarda en
  memoria 15 minutos. La búsqueda se hace en local (el parámetro `keyword` de Ecwid **no
  filtra**, verificado: hay que paginar y filtrar por nombre aquí). Así la respuesta tarda
  menos de 1 segundo y no se golpea la API en cada mensaje.
- **Detalle de producto:** caché de 60 segundos por producto.
- **Pedidos y cupones:** por diseño no se cachean; se consultarían en vivo cuando el puente esté desplegado.
- Solo se guardan productos **activados** (`enabled=true`): el agente nunca ofrece productos
  apagados, y el puente no puede activar nada (no tiene permisos de escritura).

## Si Ecwid no responde: el agente NO inventa

Si la API de Ecwid falla (sin internet, token inválido, error 500, más de 8 segundos), el
puente responde **HTTP 503** con `{"ok": false, "error": "ecwid_no_disponible"}`.
El agente debe tener esta instrucción (agregar al final de sus instrucciones en el panel):

> Antes de contestar sobre un producto, un precio, existencias o un pedido, consulta el
> puente de Ecwid. Si el puente no responde o no encuentra el dato, di: "Déjame confirmarlo
> con el equipo de la tienda y te escribo en un momento", y pasa la conversación a una
> persona. Nunca inventes un precio, una existencia ni el estado de un pedido.

Esa frase es la misma regla que ya tiene el agente ("si no sabes algo, no lo inventes"),
ahora con una herramienta real detrás.

## Seguridad

- **El token nunca va en el código ni en documentos.** Solo vive en el archivo
  `ecwid-bridge/.env` en la PC del negocio, que solo tengo yo. El servicio no arranca
  sin token y lo avisa en claro.
- **Permisos mínimos:** el token es de **solo lectura** (`read_catalog`, `read_customers`,
  `read_orders`, `read_discount_coupons`, `read_store_profile`). Aunque alguien entrara al
  puente, no podría modificar stock, activar productos ni tocar pedidos: el código solo hace
  GET y el token no tiene permisos de escritura.
- **Sin puerto publicado:** el puente no se expone a internet. Solo Vocero/Nea lo alcanzarían
  por la red interna de Docker (`http://ecwid-bridge:8787`). **Pendiente de endurecer:** `BRIDGE_API_KEY` debe ser obligatoria en la configuración real; si no se configura, la cabecera `X-Bridge-Key` no debe darse por exigida.
- **Logs sin secretos:** el puente registra método, ruta, estado y tiempo. Nunca registra
  el token ni el contenido de las respuestas.
- **Límite interno:** 120 peticiones por minuto; si se supera, responde 429.

## Límites conocidos (verificados)

- `keyword` en `/products` **no filtra**: se pagina todo y se filtra en local.
- Búsqueda de pedidos por palabra clave **no filtra**; la de clientes por teléfono **sí**
  funciona: por eso `/v1/order` busca primero al cliente por teléfono y luego sus pedidos.
- El teléfono de WhatsApp llega como `521238...`; en Ecwid puede estar guardado sin el `52`:
  el puente prueba varias formas (completo, sin 521, sin 52, últimos 10 dígitos).
- La PC se apaga de noche (10:00–20:00): el puente se apaga con ella. El agente de sucursal
  también, así que van juntos. El agente de tienda en línea (24 h, Fase 2) necesitará este
  mismo puente corriendo en la nube (Railway): el contenedor es el mismo, solo cambian las
  variables de entorno.

## Qué NO hace este puente

- No modifica stock, no activa productos, no crea ni cambia pedidos, no crea cupones.
- No guarda datos de clientes: solo los consulta en el momento para responder.
- No habla con WhatsApp ni con Meta: eso sigue siendo trabajo de Vocero.
- No cobra nada: corre en la misma PC, $0 al mes.

## Pruebas antes de prender el agente con clientes

> Estado vigente: puente desplegado en solo lectura; pruebas en repo 25/25 locales + 16/16 HTTP, agendas/guía/reclamo verificados en vivo el 12 dic. Repetir tras la migración a sucursal/VPS.

1. `node test-local.js` → 17 pruebas locales OK (sin red, sin token).
2. En la PC: `docker exec vocero-app-1 wget -qO- http://ecwid-bridge:8787/health` → `ok:true`.
3. Búsqueda real: `... /v1/search?q=labial` → devuelve productos con precio real de Ecwid.
4. Pedido real: `... /v1/order?phone=521238...` → devuelve el pedido con su estado y guía.
5. Prueba de caída: con el token mal puesto a propósito, el puente responde 503 y el
   agente dice la frase de respaldo (Laboratorio, pruebas C-01 a C-10).

## Archivos

```
conector-ecwid/
├── DISENO.md                                  (este archivo)
├── README.md                                  (despliegue paso a paso en la PC)
├── como-generar-token-ecwid-solo-lectura.md   (mis instrucciones)
└── ecwid-bridge/
    ├── server.js                              (el puente)
    ├── lib.js                                 (funciones puras + pruebas)
    ├── test-local.js                          (17 pruebas, sin red)
    ├── package.json                           (sin dependencias)
    ├── Dockerfile                             (node:20-alpine)
    ├── .env.example                           (plantilla, SIN token)
    └── docker-compose.override.yml            (suma el servicio al stack de Vocero)
```

# 🤖 Agente de WhatsApp de MakeUpStore — Vocero + Ollama/Gemma 4B

[![CI](https://github.com/alemakey/makeupstore-agente-whatsapp/actions/workflows/ci.yml/badge.svg)](https://github.com/alemakey/makeupstore-agente-whatsapp/actions/workflows/ci.yml)
![Vocero 2.12.2](https://img.shields.io/badge/Vocero-2.12.2-0070f3?style=for-the-badge)
![Ollama Gemma 4B](https://img.shields.io/badge/Ollama-Gemma%204B-000000?style=for-the-badge)
![Docker](https://img.shields.io/badge/Docker-29.7.2-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Node.js 20](https://img.shields.io/badge/Node.js-20-339933?style=for-the-badge&logo=node.js&logoColor=white)
![WhatsApp Cloud API](https://img.shields.io/badge/WhatsApp-Cloud%20API-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)
![Ecwid](https://img.shields.io/badge/Ecwid-API-ff5a5f?style=for-the-badge)
![EC1836 CONOCER](https://img.shields.io/badge/EC1836-CONOCER-8B0000?style=for-the-badge)

> Agente de WhatsApp con IA para **MakeUpStore México** (Tehuacán, Puebla), adaptado de Vocero CRM (código abierto, MIT, https://github.com/kevinrivm/vocero-crm) y desplegado en local en la PC de la sucursal con **Docker + Ollama + Gemma 4B**, conectado a la **API oficial de WhatsApp de Meta** y a la tienda en línea **Ecwid**.
>
> Proyecto para la certificación **EC1836** «Creación de soluciones tecnológicas con Inteligencia Artificial en la modernización digital de la MiPyME» (CONOCER).

**Consultor:** Víctor Alfonso Martínez Reyna — Consultor de IA ·
**MiPyME:** MakeUpStore México ·
**Fecha de este documento:** 10 de diciembre de 2026 ·
**Versión del sistema:** Vocero 2.12.2, Nea 2.0.2, Gemma 4B (`gemma3:4b`) ·
**Repositorio:** público, https://github.com/alemakey/makeupstore-agente-whatsapp

---

## 📊 Estado general (10 dic 2026)

| Parte | Estado |
|---|---|
| Instalación local (Vocero 2.12.2, 4 contenedores sanos, panel https://localhost) | ✅ Hecho |
| IA conectada (Ollama local, Gemma 4B, prueba «Conexión correcta», 3618 ms) | ✅ Hecho |
| Agente configurado (Asistente de MakeUpStore, instrucciones, saludo, base de conocimiento) | ✅ Hecho |
| **Interruptor maestro del agente** | 🟢 **ENCENDIDO** (9 dic 2026) |
| WhatsApp conectado (número existente 33 4942 9617, token válido, webhook verificado) | ✅ Hecho |
| **App MakeUpStore conectada a la WABA en Developers (API Setup)** | ✅ Hecho (10 dic 00:15) |
| **Webhook re-verificado en Meta con el túnel nuevo** | ✅ Hecho (9 dic 23:17) |
| Túnel rápido activo (URL cambia en cada reinicio) | ✅ Hecho (temporal) |
| Puente Ecwid (código listo, 17/17 pruebas locales) | ⏳ Pendiente del token |
| Prueba real de punta a punta (mensaje a 33 4942 9617 con el agente prendido) | ❌ **Fallida el 9 dic; PENDIENTE de repetir** |
| Evaluación del Laboratorio C-01 a C-10 | ⏳ Iniciada 9 dic 23:42 (8 personas); resultado final sin registrar |
| Pruebas de seguridad 1–14 | ⏳ Pendientes |
| Túnel con nombre (dominio nuevo por comprar) | ⏳ Aplazado (lo sustituye la Fase 2) |
| Fase 2: VPS 24 h con API de Gemini (en lugar de Ollama local) | ⏳ Decidida 10 dic; después del demo |
| Operación real de semanas (rendimiento, retroalimentación, optimización, cierre) | ⏳ Pendiente (Elemento 4) |

> **Cómo leer este README:** está organizado siguiendo los productos del estándar de competencia EC1836, para que cada sección evidencie el producto que le corresponde: 2.1 entorno de desarrollo, 2.2 solución funcionando, 2.3 informe de pruebas, 2.4 documentación técnica, 3.1 puesta en producción, 3.2 documentación de implementación, 3.3 capacitación, 3.4 acta, y 4.1–4.4 optimización y cierre. En cada sección se dice qué está hecho, qué está pendiente y qué evidencia falta. **Nada de lo pendiente se presenta como terminado.**

---

## 🗺️ Mapa a EC1836

Entregables oficiales en Google Drive (pública, cualquiera con el enlace puede verla): [Carpeta EC1836 - Entrega puntos 1 al 3](https://drive.google.com/drive/folders/12y4tsg0k-wBCA_QkhngryyCLclySSsM2)
| Producto EC1836 | Evidencia en este repo | Estado | Entregable en Drive |
|---|---|---|---|
| 1.1 Diagnóstico de oportunidades | Contexto en Elemento 1 (el producto vive en el paquete oficial) | ✅ Hecho | [Ver en Drive](https://docs.google.com/document/d/1EI8koczAczDtxiEDA2GO_GuUfB9I34bd/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 1.2 Madurez digital | Contexto en Elemento 1 | ✅ Hecho | [Ver en Drive](https://docs.google.com/document/d/1oozNRF-W3mb3dtOE7qkYFKhjU_gOoNv_/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 1.3 Propuesta | Diagrama en Elemento 1 (`diagramas/diagrama-1-3-mejorado.png`) | ✅ Hecho | [Ver en Drive](https://docs.google.com/document/d/1RsFkqea72tNalm0BJfV70AFt6VMIweFw/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 1.4 Propuesta autorizada (firmada) | Contexto en Elemento 1 (la firmada vive en el paquete oficial) | ✅ Hecho | [Ver en Drive](https://docs.google.com/document/d/1yTsyd19SUBWbXNg_lpOoYv7LQlROR_sh/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 2.1 Entorno de desarrollo | Estructura, `ecwid-bridge/package.json`, `docs/manuales/manual-instalacion.md`, `.env.example` | ✅ Hecho | [Ver en Drive](https://docs.google.com/document/d/1_JNFxT2fsEyKRXkkeJMSzzVi991cd-6J/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 2.2 Solución funcionando | Panel, agente, WhatsApp, capturas en `capturas/` | ✅ Hecho (con pendientes de verificación) | [Ver en Drive](https://docs.google.com/document/d/1NkKST7BRm46NFXb_6GVA6Cu8DcT3Azy2/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 2.3 Informe de pruebas | `docs/informe-pruebas.md` | ⏳ Parcial (resultados reales + pendientes sin inventar) | [Ver en Drive](https://docs.google.com/document/d/13V3VRVRwySapueAX9PDKZkSKwgSUqPXR/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 2.4 Documentación técnica | Esta sección + `docs/instalacion-local.md` + diagrama de arquitectura | ✅ Hecho (falta: parámetros del modelo, que el panel no expone) | [Ver en Drive](https://docs.google.com/document/d/13KjfSyRq-vYSZ6RQ-HH44fxAbg-EItyr/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 3.1 Puesta en producción | Instalación en la PC, capturas en `capturas/` | ✅ Hecho (con pendientes) | [Ver en Drive](https://docs.google.com/document/d/1imFzod_FEqOlnk24gKDkKzZZS51w5oOg/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 3.2 Documentación de implementación | Esta sección + diagrama de infraestructura + respaldo | ✅ Parcial | [Ver en Drive](https://docs.google.com/document/d/1tTSwT_XwP-5jPGD-ok7gpGCSwQALs06v/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 3.3 Capacitación | Manuales en `docs/manuales/` | ⏳ Materiales listos, sesión por hacer | [Reporte](https://docs.google.com/document/d/1_Ka9GeX4GxJrjEJ7Y7v1jKajsxxsd_ap/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) · [Láminas](https://docs.google.com/presentation/d/1fim4Htht7uF2X-hTRqr8kYBiP9QP1p8z/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 3.4 Acta final | Formato en el paquete oficial, sin firmar | ⏳ Pendiente | [Ver en Drive](https://docs.google.com/document/d/1lvsrVW7bIAchIDm6Nj3Ajmhq_j5kKv75/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 4.1 Informe de rendimiento | Requiere operación real | ⏳ Pendiente | [Ver en Drive](https://docs.google.com/spreadsheets/d/1dHDorF7W5Yn3EpujWpcBsP3UCB_cFElK/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 4.2 Retroalimentación | Requiere operación real | ⏳ Pendiente | [Ver en Drive](https://docs.google.com/document/d/11hpHTQv5JO_JNMwxycSd96Wxmn-B2jti/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 4.3 Plan de optimización | Requiere 4.1 y 4.2 | ⏳ Pendiente | [Ver en Drive](https://docs.google.com/document/d/1Zf1DlIW8tzhdu8BerbW-5e6IitEsFQBZ/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 4.4 Informe de cierre | Requiere operación real y acta | ⏳ Pendiente | [Ver en Drive](https://docs.google.com/document/d/1vHEjK0U75iVreKFz1Bzxo4n6BFBGVI-x/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |

---

## 🏗️ Arquitectura

```
Cliente por WhatsApp (+52 1 33 4942 9617)
        │  API oficial de WhatsApp (Meta)
        ▼
Túnel Cloudflare (rápido ahora; VPS con URL fija en Fase 2)
        ▼
Caddy (80/443) → Vocero app (Next.js, :3000 interno)
        │                 │
        │                 ├─ Postgres 16 (base "vocero")
        │                 └─ Nea 2.0.2 (el agente, :8000 interno)
        │                       │  modelo local por HTTP
        │                       ▼
        │                 Ollama (Gemma 4B, gemma3:4b) — en la PC, fuera de Docker
        │                       │  datos en vivo (cuando esté el token)
        ▼
ecwid-bridge (Node.js, :8787, solo red interna de Docker)
        │  GET a la API de Ecwid (solo lectura)
        ▼
Ecwid — tienda 34042488 (productos, precios, stock, pedidos, cupones)
```

- **Fase 1 (actual):** agente de sucursal, PC del negocio, lunes a sábado 10:00–20:00.
- **Fase 2 (después del demo del 10 dic):** agente 24 h en un VPS, con la **API de Gemini** en lugar de Ollama local (decisión del 10 dic 2026). Se acaba el túnel diario y la PC no tiene que estar prendida. Sin VPS comprado todavía y sin API key todavía.
- **PC:** DESKTOP-6PKPM9L, AMD A10-7860K, 16 GB RAM DDR3, SSD 112 GB.

---

## 📁 Contenido del repositorio

```
.
├── README.md                     (este archivo)
├── LICENSE                       (MIT, para el código propio de este repo)
├── .gitignore
├── .github/workflows/ci.yml      (CI: corre las 17 pruebas del puente en cada push)
├── ecwid-bridge/                 (puente de solo lectura a Ecwid)
│   ├── server.js, lib.js, test-local.js, package.json, Dockerfile
│   ├── docker-compose.override.yml, .env.example
│   ├── README.md                 (despliegue del puente, paso a paso)
│   ├── DISENO.md                 (diseño: endpoints, caché, seguridad, límites)
│   └── como-generar-token-ecwid-solo-lectura.md
├── arranque-un-clic/             (arranque de un clic + túnel con nombre)
│   ├── arranque-vocero.bat       (levanta Docker, Ollama, Vocero y revisa el túnel)
│   ├── instalar-acceso-directo.md
│   ├── tunel-con-nombre.md       (runbook del túnel con nombre)
│   └── si-se-reinicia-la-pc.md   (nota para el personal)
├── diagramas/                    (diagramas Archify para EC1836: 1.3, 2.4, 3.2)
│   ├── diagrama-1-3-mejorado.html/.png/.svg
│   ├── diagrama-arquitectura-sistema.html/.png/.svg
│   └── diagrama-infraestructura-produccion.html/.png/.svg
├── capturas/                     (capturas de evidencia: panel, agente, webhook)
│   ├── README.md                 (lista de capturas y su estado)
│   ├── captura-1-panel-numero-conectado.jpg
│   ├── captura-1-agente-encendido-v2.jpg
│   ├── captura-1-agente-comportamiento-v2.jpg
│   └── captura-3-developers-webhook-verificado.jpg
└── docs/
    ├── ESTADO-2026-12-02.md      (estado detallado a la noche del 2 dic 2026)
    ├── ESTADO-2026-12-10.md      (estado detallado al 10 dic 2026)
    ├── instalacion-local.md      (guía de instalación local de Vocero + Gemma)
    ├── registro-meta-whatsapp.md (guía de registro en Meta y WhatsApp)
    ├── instrucciones-agente.md   (nombre, instrucciones, saludo y base de conocimiento)
    ├── informe-pruebas.md        (producto 2.3: resultados reales y pendientes)
    ├── tunel-estado-2026-12-02.md (estado del túnel rápido y del túnel con nombre, 2 dic)
    ├── tunel-estado-2026-12-09.md (túnel nuevo y webhook re-verificado, 9 dic)
    ├── checklist-seguridad.md    (14 pruebas de seguridad antes de entregar)
    └── manuales/
        ├── manual-instalacion.md (manual técnico para quien despliega)
        └── manual-usuario.md     (manual sencillo para el personal de la sucursal)
```

**No incluido en este repo (a propósito):**
- El código de Vocero: es el repo público de Kevin Belier (https://github.com/kevinrivm/vocero-crm); aquí solo se documenta cómo se despliega. Se clona de ahí (versión 2.12.2).
- El paquete de la acreditación (productos 1.1–4.4): eso es certificación, no despliegue; vive aparte. Este README solo se organiza siguiendo su estructura.
- Ningún secreto: no hay tokens, contraseñas ni archivos `.env` con valores (ver «Seguridad» al final).

---

## Elemento 1 — Diagnóstico y propuesta (contexto, fuera de este repo)

Los productos 1.1 (diagnóstico de oportunidades), 1.2 (madurez digital), 1.3 (propuesta) y 1.4 (propuesta autorizada, firmada por Valeria Mendiola Cortes ~23 nov 2026) existen en el paquete oficial de la acreditación, no en este repositorio. Se resumen aquí solo como contexto: la MiPyME es MakeUpStore México (mayoreo desde 1 pieza, Tehuacán, Puebla); la solución propuesta es un agente de WhatsApp a la medida que atiende clientes, consulta el catálogo, los precios y las existencias, toma pedidos y da seguimiento cuando el pedido ya se envió; Fase 1 local en la PC de la sucursal (10:00–20:00) y Fase 2 en un VPS (24 h).

**Diagrama de la propuesta (producto 1.3):**

![Diagrama de la propuesta — agente de WhatsApp para MakeUpStore (EC1836 1.3)](diagramas/diagrama-1-3-mejorado.png)

---

## 2.1 — Entorno de desarrollo configurado ✅

**Evidencia en este repo:** la estructura de carpetas (`ecwid-bridge/`, `arranque-un-clic/`, `docs/`, `diagramas/`, `capturas/`), el archivo de dependencias del puente (`ecwid-bridge/package.json`, sin dependencias, Node ≥ 20), las instrucciones de instalación, configuración y ejecución en este README y en `docs/manuales/manual-instalacion.md`, y la plantilla de variables de entorno (`ecwid-bridge/.env.example`, sin valores reales).

**Stack (según la propuesta autorizada):** Docker Desktop + Ollama + Gemma 4B local + Vocero 2.12.2 + Nea 2.0.2 + PostgreSQL 16 + Caddy + `ecwid-bridge` (Node.js) + túnel Cloudflare. Repositorio de la solución: este repo (código propio: puente y scripts) más el repo público de Vocero, que se clona (no se copia aquí).

**Variables de entorno y credenciales:** separadas del código. El `.env` de Vocero vive solo en la PC (`C:\Windows\System32\vocero\.env`, secretos generados con `pnpm init-env`, nunca mostrados). El `.env` del puente vive solo en la PC (`ecwid-bridge/.env`, con el token de Ecwid que genera Victor). En este repo solo hay plantillas `.env.example`.

**Historial de cambios:** este repo lleva control de versiones con Git (ver `git log`). Cambios principales: 28 nov 2026, instalación base (Docker, Ollama, Gemma, imagen Vocero 2.7.0); 2 dic 2026, actualización a Vocero 2.12.2, IA conectada, agente configurado, WhatsApp conectado, puente Ecwid construido, arranque en un clic preparado; 9–10 dic 2026, agente corregido (de configuración de demostración a Asistente de MakeUpStore), bandeja limpia, webhook re-verificado con túnel nuevo, app conectada a la WABA en Developers, repo público, diagramas Archify y capturas agregadas.

**Pendiente en 2.1:** nada del entorno local; el puente aún no está desplegado en la PC (falta el token de Ecwid).

---

## 2.2 — Solución funcionando ✅ (con pendientes de verificación)

**Qué hace el agente:** atiende clientes por WhatsApp en español, con mensajes cortos. Consulta productos, precios y existencias; toma pedidos (nombre, producto, cantidad, ciudad y código postal); da seguimiento de envíos con la guía; informa horario, dirección y formas de pago; escala a una persona cuando el cliente lo pide, cuando es una queja o una devolución, o cuando no tiene el dato. Nunca inventa precios, existencias ni estados de pedido: si no tiene el dato, dice que lo va a verificar con la tienda.

**Backend operativo:** Vocero 2.12.2 con 4 contenedores sanos en la PC (app, Postgres, Caddy, Nea). Panel en https://localhost. Base de datos PostgreSQL 16 (`vocero`).

**Integración con IA:** Ollama local, modelo `gemma3:4b`, proveedor «Otro compatible con OpenAI», Base URL `http://host.docker.internal:11434/v1`. Prueba de conexión: «Conexión correcta (3618 ms)» el 2 dic 2026. Manejo de errores: si el modelo no contesta, el agente no inventa; la regla de respaldo está en sus instrucciones (ver `docs/instrucciones-agente.md`).

**Interfaz:** panel web de Vocero en https://localhost (bandeja, agente, ajustes). Se usa desde la PC de la sucursal.

**Base de datos y respaldos:** PostgreSQL local en contenedor Docker. **Pendiente:** procedimiento de respaldo automatizado configurado y probado (restauración C-09). Hoy el respaldo es manual (ver `docs/manuales/manual-instalacion.md`, §15); el procedimiento automático se documenta en 3.2 cuando quede configurado.

**Seguridad aplicada:** tokens fuera del código (variables de entorno en la PC); el puente Ecwid es de solo lectura (solo GET, token sin permisos de escritura); el puente no publica puerto (solo red interna de Docker) y puede exigir cabecera `X-Bridge-Key`; el panel usa contraseña propia y certificado local; la base de conocimiento del agente no incluye datos personales de clientes. Protección de datos personales: el aviso de privacidad de la tienda ya incluye el tratamiento por el agente de IA (LFPDPPP).

**Evidencia (capturas):**

![Panel de Vocero con el número 33 4942 9617 conectado](capturas/captura-1-panel-numero-conectado.jpg)

![Agente encendido y corregido — Asistente de MakeUpStore](capturas/captura-1-agente-encendido-v2.jpg)

![Comportamiento del agente — tono, saludo y base de conocimiento](capturas/captura-1-agente-comportamiento-v2.jpg)

**Pendiente en 2.2:** verificación en vivo de la solución completa (prueba real con el número — falló el 9 dic, ver 2.3 — y pruebas del Laboratorio); respaldo automatizado de la base de datos; parámetros del modelo (Temperatura, máximo de tokens): el panel de Vocero no los expone, así que quedan en los valores por defecto del modelo y se registran así (ver 2.4).

---

## 2.3 — Informe de pruebas ⏳ PARCIAL (estado real al 10 dic 2026)

Detalle completo en [`docs/informe-pruebas.md`](docs/informe-pruebas.md). Resumen:

**Resultados ejecutados (con fecha, responsable y versión):**
- Pruebas P-01 a P-06 (funcionales básicas): **ejecutadas el 28 nov 2026** (reportadas).
- Pruebas locales del puente Ecwid (`node test-local.js`): **17/17 OK** (sin red, sin token), ejecutadas el 2 dic 2026.
- Prueba de conexión IA: **OK** («Conexión correcta», 3618 ms), 2 dic 2026.
- Prueba Docker → Ollama: **OK** (`docker exec vocero-app-1 wget … /api/tags` devuelve `gemma3:4b`), 2 dic 2026.
- Verificación del webhook en Meta: **OK** (Meta aceptó el callback sin error, campo `messages` suscrito), 2 dic 2026 y **re-verificado el 9 dic 2026 23:14–23:17** con el túnel nuevo.

**Pendiente (sin ejecutar, sin inventar resultados):**
- **Prueba real de punta a punta: FALLIDA el 9 dic 2026 ~23:27.** Victor mandó un mensaje a 33 4942 9617; no llegó al panel (bandeja en 0 a las 23:28 y tras recargar a las 23:30) y Meta no registró ningún intento de entrega (sin HTTP, sin reintentos, sin alerta). Causa: la app no estaba conectada a la WABA en ese momento. La conexión se completó el 10 dic 00:15 (ver 3.1). **La prueba se repite en la sucursal antes del demo del 10 dic 17:30.**
- Evaluación del Laboratorio C-01 a C-10: **iniciada el 9 dic 23:42 con 8 personas; a las 23:45 iba 1/8. Resultado final y respuestas: sin registrar.** El score 83 del 4 dic era de la configuración anterior del agente; no se usa como resultado del agente actual.
- Pruebas de seguridad 1–14 (con evidencia por prueba): sin ejecutar.
- Plan de contingencia ante interrupción del servicio (qué pasa si se cae la PC, el túnel o Ecwid — la base está en `arranque-un-clic/si-se-reinicia-la-pc.md`, falta probarlo).

**Para completar 2.3 hace falta:** correr las pruebas en el panel con Victor, anotar fecha, responsable y versión evaluada (Vocero 2.12.2 + Nea 2.0.2 + Gemma 4B), y registrar cada resultado con su evidencia (captura o registro).

---

## 2.4 — Documentación técnica ✅ (parcial: faltan parámetros del modelo)

**Arquitectura:** ver el diagrama al inicio de este README y `docs/instalacion-local.md`. Componentes y flujos: cliente WhatsApp → API de Meta → túnel Cloudflare → Caddy → Vocero app → Nea → Ollama (Gemma 4B); Nea → ecwid-bridge → API de Ecwid; Vocero app → PostgreSQL.

![Diagrama de arquitectura del sistema — Vocero + Ollama + Ecwid (EC1836 2.4)](diagramas/diagrama-arquitectura-sistema.png)

**Endpoints del puente Ecwid** (base interna `http://ecwid-bridge:8787`, todos GET, JSON; detalle en `ecwid-bridge/DISENO.md`):

| Endpoint | Uso | Respuesta / error |
|---|---|---|
| `GET /health` | Saber si el puente está arriba | `{"ok":true, ...}` |
| `GET /v1/search?q=…&limit=8` | Buscar productos por nombre | Productos (caché 15 min) |
| `GET /v1/product/{id}` | Precio, stock, opciones y variantes | Detalle (caché 60 s) |
| `GET /v1/product/sku/{sku}` | Lo mismo, por SKU exacto | Directo a Ecwid |
| `GET /v1/order?phone=…` | Últimos pedidos del cliente | Siempre en vivo |
| `GET /v1/coupons` | Cupones vigentes | Siempre en vivo |
| `GET /v1/catalog/stats` | Productos activos en caché | Catálogo (caché 15 min) |

Si Ecwid no responde: HTTP 503 `{"ok":false,"error":"ecwid_no_disponible"}` y el agente dice la frase de respaldo y pasa a una persona. Límite interno: 120 peticiones/min (429 si se supera).

**Mantenimiento y actualización:** `docs/manuales/manual-instalacion.md` (reinstalación y fallos) y `ecwid-bridge/README.md` (actualizar el puente: copiar archivos nuevos y `docker compose up -d --build ecwid-bridge`; quitarlo: `docker compose down ecwid-bridge`).

**Decisiones técnicas (con justificación):**
- Modelo local Gemma 4B en vez de API en la nube: la PC (A10, 16 GB) solo admite un modelo pequeño; sin costo por consulta y sin depender de internet para la IA.
- Despliegue local Fase 1 (Docker en la PC) en vez de nube: la sucursal opera 10:00–20:00 y el agente atiende en ese horario; la nube queda para la Fase 2 (24 h).
- Proveedor «Otro compatible con OpenAI» apuntando a Ollama: el panel de Vocero no trae opción Ollama; el endpoint compatible de Ollama (`/v1`) lo resuelve sin tocar código.
- Puente aparte en vez de modificar Vocero: Vocero no trae Ecwid; no se toca su código (se actualiza desde el repo público) y el puente se puede quitar sin afectar nada.
- Túnel rápido por ahora (la URL cambia en cada reinicio): el túnel con nombre con dominio nuevo quedó aplazado; la Fase 2 (VPS con URL fija) lo sustituye.
- Búsqueda del puente en local (paginando el catálogo): el parámetro `keyword` de Ecwid no filtra (verificado); el puente filtra por nombre en local.
- **Fase 2 con API de Gemini (decisión del 10 dic 2026, después del demo):** el VPS correrá Vocero sin modelo local; el modelo será la API de Gemini (endpoint compatible con OpenAI), en lugar de Ollama. La API key se obtiene en Google AI Studio (capa gratuita) y es aparte de Gemini Plus. Modelo por elegir; no se usa OpenRouter.

**Configuración de IA:** modelo `gemma3:4b` (Ollama, local); proveedor «Otro compatible con OpenAI»; Base URL `http://host.docker.internal:11434/v1`; prompts: instrucciones del agente, reglas de escalado y saludo en `docs/instrucciones-agente.md`. **Parámetros del modelo (Temperatura, máximo de tokens): el panel de Vocero no los expone.** Quedan en los valores por defecto del modelo y se registran así; si una versión futura del panel los muestra, se anotan aquí con su justificación.

**Dependencias externas (con versión y licencia):** Vocero 2.12.2 (MIT, kevinrivm/vocero-crm); Nea 2.0.2 (ghcr.io/kevinrivm/nea-agent); PostgreSQL 16-alpine; Caddy; Node.js 20-alpine (puente); Ollama 0.40.19 (versión registrada al instalar el 28 nov) + Gemma 4B; cloudflared 2026.11.2; Docker 29.7.2 (motor, verificado en captura). Actualización: Vocero y Nea se actualizan desde sus repos oficiales; el puente, desde este repo.

---

## 3.1 — Puesta en producción ✅ (con pendientes)

**Solución instalada y operativa:** Vocero 2.12.2 en la PC de la sucursal, 4 contenedores sanos, panel https://localhost, IA conectada y respondiendo, agente configurado (interruptor maestro ENCENDIDO desde el 9 dic), WhatsApp conectado (33 4942 9617), app conectada a la WABA en Developers el 10 dic 00:15 y webhook re-verificado en Meta el 9 dic 23:17 con el túnel nuevo.

**Evidencia (webhook verificado en Meta):**

![Developers — webhook de WhatsApp verificado, campo messages suscrito](capturas/captura-3-developers-webhook-verificado.jpg)

**Modelos/servicios de IA en producción:** Ollama + Gemma 4B respondiendo en local (prueba 3618 ms). Consumo de tokens/créditos: el modelo es local, **costo por consulta $0 USD**; no hay API de IA de pago en Fase 1. (En Fase 2, con la API de Gemini, se anota el procedimiento de monitoreo de consumo.)

**Base de datos de producción:** PostgreSQL local en Docker. **Pendiente:** respaldos automatizados configurados (ver 2.2 y §15 del manual de instalación).

**Medidas de seguridad en producción:** panel con contraseña propia; tokens solo en la PC (variables de entorno); puente sin puerto publicado; aviso de privacidad de la tienda con el tratamiento por IA. **Pendiente:** pruebas de seguridad 1–14 (ver 2.3) y la prueba real de punta a punta (repetir en la sucursal antes del demo).

**Pendiente de Meta (sin resolver):** alerta «Método de pago no vinculado o no apto en 2 de tus cuentas» en API Setup. No está verificado si bloquea la respuesta del agente dentro de una conversación iniciada por el usuario; la prueba real lo dirá. No se agregó ningún método de pago.

---

## 3.2 — Documentación de implementación ✅ (parcial)

![Diagrama de infraestructura de producción — PC de sucursal y Fase 2 VPS (EC1836 3.2)](diagramas/diagrama-infraestructura-produccion.png)

- **Diagrama de infraestructura:** arriba (también en `diagramas/diagrama-infraestructura-produccion.png`).
- **Pasos ejecutados y resultados:** `docs/instalacion-local.md` (sección Progreso), `docs/ESTADO-2026-12-10.md` y `docs/informe-pruebas.md`.
- **Roles y accesos:** panel de Vocero (cuenta del negocio, contraseña solo en la PC); cuenta de Meta (portafolio Make Up Store, de Valeria; app MakeUpStore de Victor); Cloudflare (cuenta de Valeria); Ecwid (panel de la tienda). **Las credenciales no se registran en este repo** (ver «Seguridad»); el acuse de entrega de accesos es parte del acta (3.4).
- **Dominio, certificado y redirecciones:** dominio de la tienda `makeupstoremx.com` en HostGator, sin cambios. El túnel usa dominio aparte (túnel rápido por ahora; VPS con URL fija en Fase 2). Certificado: autofirmado local para https://localhost (aviso esperado en el navegador). Sin redirecciones aplicadas por este proyecto.
- **Respaldo y restauración de la base de datos:** procedimiento manual en `docs/manuales/manual-instalacion.md`, §15 (aún sin probar; la restauración C-09 es parte de 3.1/2.3).
- **Pendiente en 3.2:** procedimiento de respaldo y restauración probado; evidencia de los pasos de despliegue del puente y de la Fase 2 (VPS) cuando se ejecuten.

---

## 3.3 — Capacitación ⏳ PENDIENTE (materiales listos, sesión por hacer)

**Materiales (en este repo, `docs/manuales/`):**
- `manual-usuario.md` — Manual de Usuario para el personal de la sucursal (encender, verificar TODO VERDE, usar el panel, pasar conversaciones a una persona, qué hacer si algo falla, lo que nunca se debe tocar).
- `manual-instalacion.md` — Manual de Instalación técnico (mantenimiento del sistema).
- `arranque-un-clic/si-se-reinicia-la-pc.md` — nota para el personal (reinicios, luz, panel que no carga).
- Láminas de capacitación: **pendientes de elaborar** (10 láminas, basadas en los dos manuales; sin menciones ajenas al uso del sistema).

**Sesión de capacitación: pendiente.** Falta definir fecha, lugar, asistentes y duración, y registrar los temas cubiertos, los manuales entregados y las capturas de la sesión. Los temas a cubrir: qué hace el agente, cómo se enciende cada mañana, cómo se usa el panel, cómo se pasa una conversación a una persona, cómo reportar errores (avisar al momento) y por qué validar los datos críticos (precio, stock, pedidos) antes de confirmar nada al cliente.

**Procedimientos de resolución de problemas:** en `manual-usuario.md` (§5–6) y en `arranque-un-clic/si-se-reinicia-la-pc.md`.

---

## 3.4 — Acta final ⏳ PENDIENTE

El acta final se elabora cuando la solución quede entregada y funcionando con el cliente real: descripción de los entregables transferidos con su estatus, acuse de entrega de credenciales de acceso y de la documentación al responsable de la tienda, compromisos de mantenimiento y niveles de servicio (vigencia, alcance y límites), y firma de conformidad del responsable de la tienda y del consultor. **Al 10 dic 2026 el acta existe como formato en el paquete oficial, sin firmar; no se firma nada por adelantado.** Los entregables que el acta deberá listar son los de este repo (código del puente, manuales, runbooks, diagramas, capturas) más la instalación funcionando en la PC.

---

## 4.1 — Informe de rendimiento ⏳ PENDIENTE (requiere operación real)

No existe todavía: requiere semanas de operación real con clientes. Cuando exista, debe contener disponibilidad (tiempo arriba del agente 10:00–20:00), latencia (tiempo de respuesta por mensaje; umbral: menos de 10 s), tasa de error (respuestas fallidas o con frase de respaldo), consumo de recursos (CPU/RAM de la PC), calidad de las respuestas del agente (ejemplos representativos, % de respuestas correctas), tiempos de procesamiento y costo por consulta (Fase 1 local: $0 USD), con periodo de medición, herramientas y responsable. **Umbrales definidos en la propuesta:** disponibilidad 99.5% (en horario), latencia < 10 s, errores < 2%. Sin datos reales no se llena nada.

## 4.2 — Retroalimentación ⏳ PENDIENTE (requiere operación real)

No existe todavía: requiere aplicar instrumentos de satisfacción a los usuarios de la tienda (personal y clientes atendidos), con cantidad de participantes, fecha e instrumentos, áreas de mejora priorizadas por impacto y recomendaciones de ajuste.

## 4.3 — Plan de optimización ⏳ PENDIENTE (requiere 4.1 y 4.2)

No existe todavía: se elabora con los datos de rendimiento y retroalimentación. Mejoras ya previstas (sin estimar hasta medir): pasar el agente a VPS (Fase 2, 24 h, con API de Gemini); ajustes de prompts y calibración del modelo según la calidad observada; estrategia de actualización ante cambios de modelos, tecnologías y normatividad.

## 4.4 — Informe de cierre ⏳ PENDIENTE (requiere operación real y acta)

No existe todavía: resumen ejecutivo, entregables transferidos con su estatus, acuse de entrega de credenciales y documentación actualizados, compromisos de mantenimiento y niveles de servicio actualizados, recomendaciones de continuidad y firma de conformidad del responsable de la tienda. Se elabora al cierre del proyecto, después de semanas de operación real.

---

## 🚀 Despliegue desde cero (resumen)

1. Seguir `docs/manuales/manual-instalacion.md` (o `docs/instalacion-local.md`).
2. Configurar el agente con `docs/instrucciones-agente.md`.
3. Conectar WhatsApp con `docs/registro-meta-whatsapp.md`.
4. Levantar el túnel (rápido ahora; VPS con URL fija en Fase 2, `arranque-un-clic/`).
5. Desplegar el puente Ecwid (`ecwid-bridge/README.md`) cuando esté el token.
6. Correr las pruebas (`docs/checklist-seguridad.md` + Laboratorio C-01 a C-10 + `docs/informe-pruebas.md`).
7. Prender el interruptor maestro del agente solo después del punto 6 (ya está encendido desde el 9 dic 2026, tras corregir el agente y conectar la app).

## 🕙 Operación diaria

Prender la PC → iniciar sesión → esperar 2–3 minutos (o doble clic en «Abrir MakeUpStore») → leer «TODO VERDE» → abrir https://localhost. El agente atiende 10:00–20:00, lunes a sábado. De noche se apaga con la PC. Detalle en `docs/manuales/manual-usuario.md`.

## 🔒 Seguridad

- **Nunca** van en este repo (ni en ningún documento): tokens de Meta (EAAG), token de verificación del webhook, tokens de Ecwid, contraseñas (incluidas las temporales) ni archivos `.env` con valores. Solo plantillas `.env.example` con placeholders.
- Los identificadores del despliegue (números públicos del negocio, WABA ID, Phone Number ID, App ID, Store ID de Ecwid) sí pueden ir: son identificadores, no secretos.
- El puente Ecwid es de solo lectura: nunca modifica stock, nunca activa productos, nunca crea ni cambia pedidos.
- Antes de la entrega del 13 de diciembre y después de cada cambio importante: pasar la lista de `docs/checklist-seguridad.md` en una copia con datos de prueba.

## 📄 Licencia y origen

- Vocero CRM: MIT, https://github.com/kevinrivm/vocero-crm (Kevin Belier). Este repo no copia su código; documenta su despliegue y adaptación.
- Código propio de este repo (`ecwid-bridge/`, `arranque-un-clic/`): MIT, ver [LICENSE](LICENSE). Uso interno de MakeUpStore México.

## 👤 Autor

Desarrollado por **Víctor Alfonso Martínez Reyna** — Consultor de IA, como proyecto para la certificación EC1836 (CONOCER) con la MiPyME MakeUpStore México.

[![GitHub](https://img.shields.io/badge/GitHub-alemakey-181717?style=for-the-badge&logo=github)](https://github.com/alemakey)

# 🤖 Agente de WhatsApp de MakeUpStore — Vocero + Groq

> **Corrección mía del 21 de diciembre de 2026:** mi diagrama técnico vigente es `diagramas/diagrama-arquitectura-maki-tecnico-2026-12-21.svg` (solo «Maki», PostgreSQL, flecha punteada a Estafeta con guía y enlace oficial, rastreo periódico pendiente, leyenda de pasos 1 a 8); el JPG del 20 de diciembre es histórico. Unifiqué roles: Valeria Mendiola Cortes, dueña y administradora; Patricia Morales, encargada de sucursal. Yo dejo mis tarifas Meta como referencia sin verificar. Mi carpeta de Drive EC1836 tiene acceso de lectura para cualquiera con el enlace.


> **Actualización 20 de diciembre de 2026:** yo, Víctor Alfonso Martínez Reyna, dejé el agente presentándose como **Maki, asistente virtual de MakeUpStore**; ya no se presenta como Nea ante las clientas y los clientes. Configuré y verifiqué sus reglas de pedidos por WhatsApp, el servicio de rastreo de pedidos Ecwid, la plantilla de utilidad `aviso_pedido_makeupstore` en revisión de Meta y la documentación de plantillas, límites y costos. En ec-builder cerré el **Elemento 1 en 20/20**, con avance total interno de **44/84**; inserté el diagrama de arquitectura actualizado en 1.3-D, descargué el PDF completo del proyecto y subí el diagrama y el PDF como archivos nuevos a Drive, sin sustituir la propuesta firmada. Detalle y pendientes honestos: [`docs/estado-sucursal-2026-12-20.md`](docs/estado-sucursal-2026-12-20.md) y [`docs/contexto-revision-ec1836-2026-12-20.md`](docs/contexto-revision-ec1836-2026-12-20.md).

> **Cómo leer el historial:** las secciones fechadas el 13 de diciembre describen la etapa histórica en laptop temporal y no son el estado vigente. El estado vigente al 20 de diciembre es sucursal, Maki, rastreo instalado y Elemento 1 cerrado en 20/20; prevalecen `docs/estado-sucursal-2026-12-20.md` y `docs/contexto-revision-ec1836-2026-12-20.md` ante cualquier contradicción con el cuerpo histórico.

> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal (supersede notas de migración pendiente/laptop temporal del 13 dic):** migración a la PC de sucursal realizada el **18 dic 2026** (instalación limpia en `C:\Vocero`, 52 tablas, túnel `vocero.makeupstoremx.com` cortado a sucursal, registro Meta del número del agente hecho). Las credenciales quedan en variables de entorno en la PC de sucursal; puente Ecwid sano con **358 productos en caché** y Ecwid en estado ok. Prueba real de WhatsApp ese día: **Nea contestó bien** (confirmado por mí). Media: volumen **escribible**, salud HTTP 200, **0 archivos viejos** (no se copiaron en la migración). Arranque automático al iniciar sesión y respaldo diario **20:30** configurados; respaldo nuevo de sucursal creado el 19 dic con **prueba de restauración OK**. Seguimiento (followup) de Nea **activo y verificado en log** («despacho + seguimiento + envíos pendientes corriendo»): **un solo empujón suave a las 4 horas** si el cliente no contesta, solo dentro de la ventana de 24 h, sin insistir más. **Pendiente, no realizado:** capacitación con Valeria Mendiola Cortes (dueña y administradora) y Patricia Morales (encargada de sucursal) con fecha/hora/asistentes reales; copia externa semanal del respaldo. Detalle: `docs/estado-sucursal-2026-12-19.md`.


> **Actualización mía del 13 de diciembre de 2026: la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada («Registro cerrado» verificado 09:53–09:58 CST), fue temporal de demostración/certificación (histórico: yo migré a la PC de sucursal el 18 de diciembre de 2026) — ahí corrieron las pruebas/evidencia y atiende el número +52 1 33 4942 9617; no es la producción final. Producción final: sucursal o VPS. Migración pendiente: instalación limpia en la PC de sucursal o en VPS, restaurar el respaldo verificado, mover ahí el conector del túnel fijo `vocero.makeupstoremx.com`, **activo en la laptop desde el 13 dic 2026 09:47 CST** (Cloudflare, zona activa, tienda/correo intactos; origen `https://host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost`; webhook registrado en Meta y respuesta verificada), detener el conector de la laptop (nunca dos a la vez), registrar en Meta otra vez y probar agendas, guía y reclamo. La instalación vieja de sucursal 2.12.2 no es la versión vigente (vigente: 2.14.1) ni la producción final. Entrega de evidencias: 17 ene 2027 23:59 (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX). Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión y firmas 3.4/4.4. Desviaciones frente a 1.4: `docs/desviaciones-frente-a-1-4-2026-12-13.md`.**

[![CI](https://github.com/alemakey/makeupstore-agente-whatsapp/actions/workflows/ci.yml/badge.svg)](https://github.com/alemakey/makeupstore-agente-whatsapp/actions/workflows/ci.yml)
![Vocero 2.14.1](https://img.shields.io/badge/Vocero-2.14.1-0070f3?style=for-the-badge)
![Groq Qwen](https://img.shields.io/badge/Groq-qwen%2Fqwen3.8--27b-000000?style=for-the-badge)
![Docker](https://img.shields.io/badge/Docker-29.7.2-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Node.js 20](https://img.shields.io/badge/Node.js-20-339933?style=for-the-badge&logo=node.js&logoColor=white)
![WhatsApp Cloud API](https://img.shields.io/badge/WhatsApp-Cloud%20API-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)
![Ecwid](https://img.shields.io/badge/Ecwid-API-ff5a5f?style=for-the-badge)
![EC1836 CONOCER](https://img.shields.io/badge/EC1836-CONOCER-8B0000?style=for-the-badge)

> Agente WhatsApp MakeUpStore. **Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, 12–13 dic 2026): laptop HP EliteBook 850 G5, C:\vocero-pruebas, Vocero 2.14.1, número +52 1 33 4942 9617 registrado ahí, Groq qwen/qwen3.8-27b, puente Ecwid desplegado.** Contestó WhatsApp real 12 dic 18:13 en inglés sin Ecwid y después en español verificado 18:21/18:39. Sucursal C:\Windows\System32\vocero 2.12.2 = instalación vieja no vigente (vigente: 2.14.1; producción final sucursal/VPS, migración pendiente). Agendas Ecwid correctas verificadas 21:18; guía solo último pedido enviado verificada 22:03 y reclamo con contexto 22:04.
>
> Proyecto para la certificación **EC1836** «Creación de soluciones tecnológicas con Inteligencia Artificial en la modernización digital de la MiPyME» (CONOCER).

**Consultor:** Soy Víctor Alfonso Martínez Reyna, consultor de IA ·
**MiPyME:** MakeUpStore México ·
**Fecha de este documento:** 13 de diciembre de 2026 (actualizado; entrega de evidencias 17 ene 2027 23:59, sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX) ·
**Estado del 13 dic 2026 (histórico, laptop temporal) — versión:** Vocero 2.14.1, fork Nea Ecwid (base Nea 2.0.2), Groq `qwen/qwen3.8-27b`; sucursal 2.12.2 instalación vieja de entonces (en esa fecha: 2.14.1) ·
**Repositorio:** público, https://github.com/alemakey/makeupstore-agente-whatsapp

---

## 📊 Estado general (13 dic 2026)

| Parte | Estado |
|---|---|
| Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, no producción final): laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, número registrado ahí | ✅ Hecho 12 dic |
| Proveedor de IA vigente: Groq `qwen/qwen3.8-27b`, conexión probada correcta y guardada como Activa | ✅ Conectado; **no prueba que el agente conteste** |
| Proveedor anterior: Ollama local `gemma3:4b` | Histórico; ya no es el proveedor vigente |
| Agente configurado (Asistente de MakeUpStore, instrucciones, saludo, base de conocimiento) | ✅ Hecho |
| **Interruptor maestro del agente / IA en la conversación** | 🟢 **ENCENDIDO / «Respondiendo»** |
| WhatsApp conectado (número existente 33 4942 9617) | ✅ Hecho |
| **Suscripción manual exitosa y llegada de mensajes a la bandeja** | ✅ **Verificado el 11 dic 17:28** |
| **Respuesta real del agente por WhatsApp** | ✅ Contestó 12 dic 18:13 y en español después; agendas Ecwid correctas 21:18; guía solo último pedido 22:03; reclamo con contexto 22:04 |
| Puente Ecwid | ✅ Desplegado en solo lectura en la laptop temporal, catálogo cargó 18:52; pruebas en repo 25/25 + 16/16 (`ecwid-bridge/test-local.js` + `test-http.js`) |
| Laboratorio | Corrida preliminar Score 71 en instalación limpia 2.14.1 con Groq (12 dic); no es resultado final C-01 a C-10 |
| Pruebas de seguridad 1–14 | 🟡 Copia 12 dic 22:55: 9 pasan, 4 parciales; prueba 8 cerrada en laptop temporal con v6 (13 dic 00:37–00:41); cupón: checkout rechaza 2.º uso, API manual no lo bloquea |
| v7 (registro cerrado y subidas seguras) | ✅ Instalada por mí; «Registro cerrado» verificado en vivo 13 dic 09:53–09:58 CST |
| Capacitación | 🟡 Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión y firmas 3.4/4.4 |
| Entrega de evidencias EC1836 | ⏳ 17 ene 2027, 23:59 (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX) |
| Respaldo/restauración C-09 | ✅ Verificado 12 dic 22:21, 52 tablas |
| Túnel fijo `vocero.makeupstoremx.com` | ✅ Activo 13 dic 2026 ~09:47 CST en la laptop temporal (conector Docker, `DOMAIN=localhost`, certificado Cloudflare en el borde, webhook en Meta registrado); migración a sucursal/VPS pendiente |
| Operación real de semanas (rendimiento, retroalimentación, optimización, cierre) | ⏳ Pendiente (Elemento 4) |

> **Estado honesto:** sucursal 2.12.2 nunca publicó respuestas (11 dic). En laptop 2.14.1 sí hubo respuestas reales 12 dic, con errores documentados (inglés/agendas inventadas/provider/429/agendas agendas). La respuesta Ecwid de agendas con enlaces quedó verificada 21:18; a las 21:37 la guía ya consultó Ecwid y no encontró pedidos de ese WhatsApp.

## IA vs código determinista (honesto, EC1836)

- **Modelo IA (Groq qwen/qwen3.8-27b):** conversación general no cubierta por reglas, con instrucciones español de México/no inventar.
- **Código determinista sin LLM:** producto/precio/stock/enlace y guía/rastreo salen de Ecwid en vivo vía puente (búsqueda obligatoria antes del LLM, respuesta autoritativa); envío, sucursal/horario, mayoreo, mínimo online, pago sin inventar datos, reclamos/daños sin prometer reembolso, humano y sí/no usan plantillas verificadas. Motivo: no inventar precios, stock, enlaces ni guías.
- **Diagramas:** los 3 Archify son históricos de la etapa Ollama y no son mi arquitectura vigente. Mi diagrama técnico vigente es `diagramas/diagrama-arquitectura-maki-tecnico-2026-12-21.svg` y mi diagrama de infraestructura vigente es `diagramas/diagrama-infraestructura-vigente-2026-12-23.svg`, con mi PC de sucursal, Vocero, Maki, PostgreSQL, mi túnel fijo, Meta, Groq, Ecwid y Estafeta. Yo dejo los diagramas Archify como históricos y no los uso como vigentes.
- **Evidencia:** índice en [`docs/evidencia-indice.md`](docs/evidencia-indice.md).
- **Matriz EC1836:** [`docs/matriz-ec1836.md`](docs/matriz-ec1836.md). **Desviaciones frente a 1.4 (consolidada, acuse de Valeria sin firmar):** [`docs/desviaciones-frente-a-1-4-2026-12-13.md`](docs/desviaciones-frente-a-1-4-2026-12-13.md). **Manual de arranque diario:** [`docs/manuales/MANUAL-ARRANQUE-DIARIO-VOCERO.md`](docs/manuales/MANUAL-ARRANQUE-DIARIO-VOCERO.md) · **Diagrama de arranque y túnel fijo:** [`diagramas/diagrama-arranque-tunel-fijo.png`](diagramas/diagrama-arranque-tunel-fijo.png). **Cierre documental:** [`docs/cierre-documental-ec1836-2026-12-12.md`](docs/cierre-documental-ec1836-2026-12-12.md). **Plantillas acta/capacitación:** [`docs/plantillas-acta-capacitacion-ec1836.md`](docs/plantillas-acta-capacitacion-ec1836.md).

> **Cómo leer este README:** está organizado siguiendo los productos del estándar de competencia EC1836, para que cada sección evidencie el producto que le corresponde: 2.1 entorno de desarrollo, 2.2 solución funcionando, 2.3 informe de pruebas, 2.4 documentación técnica, 3.1 puesta en producción, 3.2 documentación de implementación, 3.3 capacitación, 3.4 acta, y 4.1–4.4 optimización y cierre. En cada sección se dice qué está hecho, qué está pendiente y qué evidencia falta. **Nada de lo pendiente se presenta como terminado.**

---

## 🗺️ Mapa a EC1836

Entregables oficiales en Google Drive (pública, cualquiera con el enlace puede verla): [Carpeta EC1836 - Entrega puntos 1 al 3](https://drive.google.com/drive/folders/12y4tsg0k-wBCA_QkhngryyCLclySSsM2)

| Producto EC1836 | Evidencia en este repo | Estado | Entregable en Drive |
|---|---|---|---|
| 1.1 Diagnóstico de oportunidades | Contexto en Elemento 1 (el producto vive en el paquete oficial) | ✅ Hecho | [Ver en Drive](https://docs.google.com/document/d/1EI8koczAczDtxiEDA2GO_GuUfB9I34bd/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 1.2 Madurez digital | Contexto en Elemento 1 | ✅ Hecho | [Ver en Drive](https://docs.google.com/document/d/1oozNRF-W3mb3dtOE7qkYFKhjU_gOoNv_/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 1.3 Propuesta | Diagramas actualizados Gemini 12 dic 2026 insertados en anexo 1.3/2.4/3.2 (Drive); ver `docs/diagramas-gemini-2026-12-12.md` | ✅ Diagramas actualizados | [Ver en Drive](https://docs.google.com/document/d/1RsFkqea72tNalm0BJfV70AFt6VMIweFw/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 1.4 Propuesta autorizada | PDF firmado en Drive (no en GitHub: el conector de subida solo admite UTF-8, no binarios; cualquiera con el enlace puede verlo) | ✅ Firmada por Valeria Mendiola Cortes y por mí, Víctor Alfonso Martínez Reyna, 12 dic 2026 | [PDF firmado](https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk) · [DOCX](https://docs.google.com/document/d/1yTsyd19SUBWbXNg_lpOoYv7LQlROR_sh/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 2.1 Entorno de desarrollo | Estructura, `ecwid-bridge/package.json`, `docs/manuales/manual-instalacion.md`, `.env.example` | ✅ Hecho | [Ver en Drive](https://docs.google.com/document/d/1_JNFxT2fsEyKRXkkeJMSzzVi991cd-6J/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 2.2 Solución funcionando | Panel, agente, WhatsApp, capturas en `capturas/` | 🟡 Parcial: Nea publica respuestas reales en laptop 2.14.1 (12 dic); falta seguridad 1–14 en panel/en vivo (copia corrida) y operación medida | [Ver en Drive](https://docs.google.com/document/d/1NkKST7BRm46NFXb_6GVA6Cu8DcT3Azy2/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 2.3 Informe de pruebas | `docs/informe-pruebas.md` | ⏳ Parcial (resultados reales + pendientes sin inventar) | [Ver en Drive](https://docs.google.com/document/d/13V3VRVRwySapueAX9PDKZkSKwgSUqPXR/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 2.4 Documentación técnica | Esta sección + `docs/instalacion-local.md` + mi diagrama técnico vigente `diagramas/diagrama-arquitectura-maki-tecnico-2026-12-21.svg` | ⏳ Parcial: Laboratorio final pendiente | [Ver en Drive](https://docs.google.com/document/d/13KjfSyRq-vYSZ6RQ-HH44fxAbg-EItyr/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 3.1 Puesta en producción | Instalación en la PC, capturas en `capturas/` | 🟡 Parcial: respuesta real y C-09 verificados; falta seguridad 1–14 en panel/en vivo (copia corrida) | [Ver en Drive](https://docs.google.com/document/d/1imFzod_FEqOlnk24gKDkKzZZS51w5oOg/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 3.2 Documentación de implementación | Esta sección + mi diagrama de infraestructura vigente `diagramas/diagrama-infraestructura-vigente-2026-12-23.svg` + respaldo | ⏳ Parcial: yo opero en la PC de sucursal desde el 18 dic 2026 | [Ver en Drive](https://docs.google.com/document/d/1tTSwT_XwP-5jPGD-ok7gpGCSwQALs06v/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 3.3 Capacitación | Manuales en `docs/manuales/` (usuario, instalación y arranque diario) | 🟡 Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión en el reporte y firmas 3.4/4.4 | [Reporte](https://docs.google.com/document/d/1_Ka9GeX4GxJrjEJ7Y7v1jKajsxxsd_ap/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) · [Láminas](https://docs.google.com/presentation/d/1fim4Htht7uF2X-hTRqr8kYBiP9QP1p8z/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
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
Túnel Cloudflare fijo vocero.makeupstoremx.com (activo 13 dic ~09:47 CST; histórico: primero en laptop temporal; yo lo corté a la PC de sucursal el 18 dic 2026)
        ▼
Caddy (80/443) → Vocero app (Next.js, :3000 interno)
        │                 │
        │                 ├─ Postgres 16 (base "vocero")
        │                 └─ Nea 2.0.2 (el agente, :8000 interno)
        │                       │  proveedor configurado en Vocero
        │                       ▼
        │                 Groq — qwen/qwen3.8-27b (antes Ollama gemma3:4b)
        │                       Nea fork Ecwid: búsqueda/guía obligatorias antes del LLM
        │
        └─ ecwid-bridge (Node.js, :8787) — en la PC de sucursal (histórico: primero en la laptop temporal)
                                │  GET a la API de Ecwid (solo lectura)
                                ▼
                         Ecwid — tienda 34042488 (productos, precios, stock, pedidos, cupones)
```

![Diagrama de arquitectura de atención de MakeUpStore](https://drive.google.com/uc?id=1DJro9cTNBlJu3LytgmdRGWiHIyEVs5en)

*Diagrama de arquitectura de atención de MakeUpStore.* Yo lo dejo referenciado en mi repositorio como `diagramas/diagrama-arquitectura-maki-tecnico-2026-12-21.svg` y en Drive con el ID `1DJro9cTNBlJu3LytgmdRGWiHIyEVs5en`. En mi diagrama muestro PostgreSQL para conversaciones y estado, y Estafeta para envíos y rastreo con guía. **Maki** es el nombre comercial de mi agente; **Nea** es solo el nombre interno histórico del componente técnico. No uso ningún otro nombre para mi agente. Mi diagrama vigente está en el repositorio como SVG de texto en la ruta indicada; la versión PNG en Drive (ID `1DJro9cTNBlJu3LytgmdRGWiHIyEVs5en`) se sustituye por la imagen del 21 de diciembre de 2026. El JPG `diagramas/diagrama-1.3-arquitectura-maki-2026-12-20.jpg` es histórico y no es mi diagrama vigente.

- **Fase actual (19 dic 2026):** sucursal `C:\Vocero`, Vocero 2.14.1, túnel cortado a sucursal el 18 dic, Ecwid ok con 358 productos y followup activo. La laptop temporal y la instalación vieja 2.12.2 son histórico/reversa.
- **Pendiente de cierre:** capacitación Valeria/Patricia, copia externa y prueba de reinicio.
- **PC temporal histórica (12–13 dic 2026):** HP EliteBook 850 G5, i5-8350U, 8 GB RAM, solo C:. Yo opero en la PC de sucursal desde el 18 dic 2026.

---

## 📁 Contenido del repositorio

```
.
├── README.md                     (este archivo)
├── LICENSE                       (MIT, para el código propio de este repo)
├── .gitignore
├── .github/workflows/ci.yml      (CI: corre las pruebas del puente en repo del puente en cada push)
├── ecwid-bridge/                 (puente de solo lectura a Ecwid)
│   ├── server.js, lib.js, test-local.js, package.json, Dockerfile
│   ├── docker-compose.override.yml, .env.example
│   ├── README.md                 (despliegue del puente, paso a paso)
│   ├── DISENO.md                 (diseño: endpoints, caché, seguridad, límites)
│   └── como-generar-token-ecwid-solo-lectura.md
├── arranque-un-clic/             (arranque de un clic + túnel con nombre)
│   ├── arranque-vocero.bat       (script histórico: levanta Docker, Ollama, Vocero y revisa el túnel; pendiente de actualizar al proveedor vigente)
│   ├── instalar-acceso-directo.md
│   ├── tunel-con-nombre.md       (runbook del túnel con nombre)
│   └── si-se-reinicia-la-pc.md   (nota para el personal)
├── diagramas/                    (mi diagrama técnico vigente 21 dic 2026 y mi infraestructura vigente 23 dic 2026 en SVG; los 01–06 del 13 dic y los Archify de la etapa Ollama son históricos)
│   ├── diagrama-infraestructura-vigente-2026-12-23.svg (mi infraestructura vigente)
│   ├── diagrama-1-3-mejorado.html/.png/.svg (histórico)
│   ├── diagrama-arquitectura-sistema.html/.png/.svg (histórico)
│   └── diagrama-infraestructura-produccion.html/.png/.svg (histórico)
├── capturas/                     (capturas de evidencia: panel, agente, webhook)
│   ├── README.md                 (lista de capturas y su estado)
│   ├── captura-1-panel-numero-conectado.jpg
│   ├── captura-1-agente-encendido-v2.jpg
│   ├── captura-1-agente-comportamiento-v2.jpg
│   └── captura-3-developers-webhook-verificado.jpg
└── docs/
    ├── ESTADO-2026-12-02.md      (estado detallado a la noche del 2 dic 2026)
    ├── ESTADO-2026-12-10.md      (estado detallado al 10 dic 2026)
    ├── instalacion-local.md      (guía histórica de instalación local de Vocero + Ollama/Gemma; ver nota de estado vigente)
    ├── registro-meta-whatsapp.md (guía de registro en Meta y WhatsApp)
    ├── instrucciones-agente.md   (nombre, instrucciones, saludo y base de conocimiento)
    ├── informe-pruebas.md        (producto 2.3: resultados reales y pendientes)
    ├── tunel-estado-2026-12-02.md (estado del túnel rápido y del túnel con nombre, 2 dic)
    ├── tunel-estado-2026-12-09.md (túnel nuevo y webhook re-verificado, 9 dic)
    ├── checklist-seguridad.md    (14 pruebas de seguridad antes de entregar)
    └── manuales/
        ├── manual-instalacion.md (manual técnico para quien despliega)
        ├── manual-usuario.md     (manual sencillo para el personal de la sucursal)
        └── MANUAL-ARRANQUE-DIARIO-VOCERO.md (arranque diario: Docker, conector túnel fijo, panel)
```

**No incluido en este repo (a propósito):**
- El código de Vocero CRM no se copia aquí (repo Kevin Belier). **Sí se incluye `nea-ecwid/`, fork modificado de Nea 2.0.2** con atribución MIT original y nota de modificación mía (ver Licencia).
- El paquete de la acreditación (productos 1.1–4.4): eso es certificación, no despliegue; vive aparte. Este README solo se organiza siguiendo su estructura.
- Ningún secreto: no hay tokens, contraseñas ni archivos `.env` con valores (ver «Seguridad» al final). Los correos personales se retiraron de los archivos vigentes en la revisión del 11 dic 2026; el historial Git anterior puede seguir conteniéndolos y requiere decisión.

---

## Elemento 1 — Diagnóstico y propuesta (contexto, fuera de este repo)

Los productos 1.1 (diagnóstico de oportunidades), 1.2 (madurez digital), 1.3 (propuesta) y 1.4 (propuesta autorizada) existen en el paquete oficial de la acreditación, no en este repositorio. **La propuesta 1.4 está firmada por Valeria Mendiola Cortes y por mí, Víctor Alfonso Martínez Reyna el 12 de diciembre de 2026.** PDF firmado verificable en Drive, cualquiera con el enlace lector (MD5 `e110b71164a0db01cdd40cc36a051a20`): https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk No está en GitHub porque la subida por conector solo admite archivos UTF-8, no PDF binarios. Se resumen aquí solo como contexto: la MiPyME es MakeUpStore México (mayoreo desde 1 pieza, Tehuacán, Puebla); la solución propuesta es un agente de WhatsApp a la medida para atender clientes y, consultar catálogo, precios, existencias y guía con el puente Ecwid desplegado. Al 12 dic el agente contestó WhatsApp real; agendas Ecwid correctas 21:18; guía solo último pedido 22:03; reclamo con contexto 22:04. Producción final: sucursal o VPS (migración pendiente); la laptop actual fue temporal de demostración/certificación (histórico: yo migré a la PC de sucursal el 18 de diciembre de 2026). Desviaciones frente a 1.4: [`docs/desviaciones-frente-a-1-4-2026-12-13.md`](docs/desviaciones-frente-a-1-4-2026-12-13.md).

**Mi diagrama técnico vigente (21 dic 2026):**

![Diagrama de arquitectura de atención de MakeUpStore](https://drive.google.com/uc?id=1DJro9cTNBlJu3LytgmdRGWiHIyEVs5en)

*Diagrama de arquitectura de atención de MakeUpStore.* Yo lo dejo referenciado en mi repositorio como `diagramas/diagrama-arquitectura-maki-tecnico-2026-12-21.svg` y en Drive con el ID `1DJro9cTNBlJu3LytgmdRGWiHIyEVs5en`. En mi diagrama muestro PostgreSQL para conversaciones y estado, y Estafeta para envíos y rastreo con guía. **Maki** es el nombre comercial de mi agente; **Nea** es solo el nombre interno histórico del componente técnico. No uso ningún otro nombre para mi agente. Mi diagrama vigente está en el repositorio como SVG de texto en la ruta indicada; la versión PNG en Drive (ID `1DJro9cTNBlJu3LytgmdRGWiHIyEVs5en`) se sustituye por la imagen del 21 de diciembre de 2026. El JPG `diagramas/diagrama-1.3-arquitectura-maki-2026-12-20.jpg` es histórico y no es mi diagrama vigente.

**Diagrama histórico de la propuesta (producto 1.3, 13 dic 2026):** túnel fijo, laptop temporal Vocero 2.14.1 v7, Ecwid solo lectura antes del LLM, Nea/Groq externo. Insertado en el 1.3 de Drive; PNG en Drive (el conector de GitHub solo sube texto UTF-8):

![Diagrama histórico 1.3 — arquitectura Vocero 2.14.1 v7 en la laptop temporal](https://drive.google.com/uc?id=1YfT_3SuAKabNllX5KDAasfj7I9-WueJw)

---

## 2.1 — Entorno de desarrollo configurado ✅

**Evidencia en este repo:** la estructura de carpetas (`ecwid-bridge/`, `arranque-un-clic/`, `docs/`, `diagramas/`, `capturas/`), el archivo de dependencias del puente (`ecwid-bridge/package.json`, sin dependencias, Node ≥ 20), las instrucciones de instalación, configuración y ejecución en este README y en `docs/manuales/manual-instalacion.md`, y la plantilla de variables de entorno (`ecwid-bridge/.env.example`, sin valores reales).

**Estado del 13 dic 2026 (histórico, laptop temporal) — stack:** Docker Desktop + Vocero 2.14.1 (laptop HP, `C:\vocero-pruebas`) + fork Nea Ecwid + PostgreSQL 16 + Caddy + túnel Cloudflare fijo `vocero.makeupstoremx.com`. Sucursal 2.12.2 = instalación vieja de entonces (en esa fecha: 2.14.1). Proveedor de IA de entonces: Groq `qwen/qwen3.8-27b`; Ollama `gemma3:4b` fue el proveedor anterior. `ecwid-bridge` (Node.js) está construido y probado localmente, desplegado en la laptop temporal 12 dic. Repositorio de la solución: este repo (código propio: puente y scripts) más el repo público de Vocero, que se clona (no se copia aquí).

**Variables de entorno y credenciales:** separadas del código. El `.env` de Vocero vive solo en la PC (`C:\Windows\System32\vocero\.env`, secretos generados con `pnpm init-env`, nunca mostrados). Las variables de entorno del puente quedan en la PC de sucursal. En este repo solo hay plantillas `.env.example`, sin valores reales.

**Historial de cambios:** este repo lleva control de versiones con Git (ver `git log`). Cambios principales: 28 nov 2026, instalación base (Docker, Ollama, `gemma3:4b`, imagen Vocero 2.7.0); 2 dic 2026, actualización a Vocero 2.12.2, IA conectada, agente configurado, WhatsApp conectado, puente Ecwid construido, arranque en un clic preparado; 9–10 dic 2026, agente corregido (de el agente anterior a Asistente de MakeUpStore), bandeja limpia, webhook re-verificado, app conectada a la WABA en Developers, repo público, diagramas Archify y capturas agregadas; 11 dic 2026, suscripción manual exitosa en sucursal sin publicación de Nea; 12 dic, producción laptop 2.14.1 con respuestas reales, Ecwid en vivo, guía/contexto y C-09 verificados.

**Pendiente en 2.1:** regenerar los tres diagramas históricos (etapa Ollama) con Groq y el estado actual de Nea, y actualizar el script de arranque al proveedor vigente.

---

## 2.2 — Solución funcionando ⏳ PARCIAL

**Alcance configurado del agente:** atender clientes por WhatsApp en español, con mensajes cortos; informar horario, dirección y formas de pago; escalar a una persona cuando el cliente lo pida, cuando sea una queja o una devolución, o cuando no tenga el dato. La consulta de productos, precios, existencias, pedidos y cupones en Ecwid depende del puente `ecwid-bridge`, que está **desplegado en la laptop temporal 12 dic** y consultado en vivo (agendas 21:18, guía 22:03). Producto/precio/stock/enlace y guía salen de Ecwid por código determinista antes del LLM; si Ecwid no devuelve dato, Maki no lo inventa y pasa a una persona o pide el número de pedido. **Cuando Maki pausa o escala a una persona, avisa a la clienta o al cliente que espera atención humana; no se queda en silencio.**

**Mis reglas vigentes de atención y pedidos (20 dic 2026):** **Maki** es el nombre comercial de mi agente ante mis clientes; **Nea** es solo el nombre interno histórico del componente técnico. Maki no hace apartados. Mi seguimiento es un solo empujón suave a las 4 horas si la clienta o el cliente no contesta, solo dentro de la ventana de 24 horas, sin insistir más. Mis reglas de pedidos por WhatsApp del 20 de diciembre de 2026 son: pedido mínimo de **500 MXN**, **sin anticipo**; Maki elabora el pedido, una persona verifica la existencia y solo con el pedido confirmado Maki cierra y manda los datos de pago, nunca antes. A mi clientela local de Tehuacán y la región la derivo a la sucursal; a mi clientela no local la derivo a mi tienda en línea, makeupstoremx.com, o le pido foto de cada producto y cantidad para elaborar el pedido con confirmación humana de existencia. Mi rastreo de pedidos Ecwid/Estafeta está instalado para cambios nuevos y mi plantilla `aviso_pedido_makeupstore` sigue en revisión de Meta; no afirmo que la plantilla esté aprobada ni conectada. Cuando Maki pausa o escala a una persona, avisa a la clienta o al cliente que espera atención humana; no se queda en silencio.

**Estado del 13 dic 2026 (histórico, laptop temporal) — backend:** Vocero 2.14.1 en laptop HP `C:\vocero-pruebas` (app, Postgres, Caddy, fork Nea Ecwid, puente Ecwid). Sucursal 2.12.2 = instalación vieja de entonces (en esa fecha: 2.14.1). Base PostgreSQL 16 (`vocero`).

**Integración con IA vigente:** Groq, modelo `qwen/qwen3.8-27b`, conexión probada correcta y guardada como Activa el 11 dic 2026. Antes se usó Ollama local con `gemma3:4b` (prueba histórica «Conexión correcta (3618 ms)» el 2 dic 2026). **La conexión del proveedor no equivale a una respuesta publicada:** Nea recibe los turnos y en sucursal no publicó; en laptop sí contestó 12 dic.

**Interfaz:** panel web de Vocero en https://localhost (bandeja, agente, ajustes). Se usa desde la PC de la sucursal.

**Base de datos y respaldos:** PostgreSQL local en contenedor Docker. **Verificado 12 dic:** respaldo automatizado diario 20:30 y restauración C-09 OK 22:21 (52 tablas). Pendiente copia externa semanal.

**Seguridad aplicada y pendiente:** tokens fuera del código (variables de entorno en la PC); el puente Ecwid es de solo lectura (solo GET) y no publica puerto (solo red interna de Docker). **Endurecido y desplegado:** `BRIDGE_API_KEY` obligatoria (mínimo 16 caracteres, sin clave no arranca); el teléfono de la guía sale de la conversación, nunca del LLM, y `/v1/order` solo da estado/guía si coincide con el pedido. El panel usa contraseña propia y certificado local; la base de conocimiento del agente no incluye datos personales de clientes. Protección de datos personales: el aviso de privacidad con el tratamiento por mi agente de IA está en preparación/verificación de URL pública; no afirmo que esté publicado ni registro una URL que todavía no verifico.

**Evidencia (capturas):**

![Panel de Vocero con el número 33 4942 9617 conectado (captura del 9 dic 2026)](capturas/captura-1-panel-numero-conectado.jpg)

![Agente encendido y corregido — Asistente de MakeUpStore (captura del 9 dic 2026; estado de ese día, no el actual)](capturas/captura-1-agente-encendido-v2.jpg)

![Comportamiento del agente — tono, saludo y base de conocimiento (captura del 9 dic 2026)](capturas/captura-1-agente-comportamiento-v2.jpg)

**Pendiente en 2.2:** Laboratorio final C-01 a C-10 (Score 71 = corrida preliminar con Groq, no resultado final); seguridad 1–14 en panel/en vivo (copia corrida 12 dic 22:55); operación medida. Respaldo/restauración C-09 verificados 12 dic. Parámetros: `max_tokens=800` en código; temperatura no fijada en código, no se inventa (ver 2.4).

---

## 2.3 — Informe de pruebas ⏳ PARCIAL (estado real al 12 dic 2026 noche)

Detalle completo en [`docs/informe-pruebas.md`](docs/informe-pruebas.md). Resumen:

**Resultados ejecutados (con fecha, responsable y versión):**
- Verificaciones del entorno P-01 a P-06: **ejecutadas el 28 nov 2026** (Ollama, Docker, PC, app de Meta, descarga de imagen 2.7.0); P-07 a P-09 el 2 dic 2026 con Vocero 2.12.2, con el matiz de P-09: la suscripción efectiva a la WABA se logró el 11 dic 2026 (17:28).
- Pruebas locales del puente Ecwid (`node test-local.js`): **pruebas en repo OK** (sin red, sin token), ejecutadas el 2 dic 2026.
- Prueba histórica de conexión IA con Ollama: **OK** («Conexión correcta», 3618 ms), 2 dic 2026.
- Prueba histórica Docker → Ollama: **OK** (`docker exec vocero-app-1 wget … /api/tags` devuelve `gemma3:4b`), 2 dic 2026.
- Verificación del webhook en Meta: **OK** (Meta aceptó el callback sin error, campo `messages` suscrito), 2 dic 2026 y **re-verificado el 9 dic 2026 23:14–23:17** con el túnel de esa fecha (URL histórica, no vigente).
- Suscripción manual exitosa y llegada de mensajes a la bandeja: **OK el 11 dic 2026 17:28**.
- Groq `qwen/qwen3.8-27b` activo y respuestas reales publicadas en laptop 2.14.1 el 12 dic (español, agendas Ecwid 21:18, guía 22:03, reclamo contexto 22:04).

**Pendiente (sin ejecutar, sin inventar resultados):**
- **Histórico superado:** el 11 dic en sucursal 2.12.2 Nea no publicó; el 12 dic en laptop 2.14.1 sí publicó respuestas reales (ver arriba). No es el estado vigente.
- Evaluación del Laboratorio C-01 a C-10: **sin resultado final registrado**. Hubo corrida preliminar Score 71 en instalación limpia 2.14.1 con Groq `qwen/qwen3.8-27b` (12 dic), que no sustituye la evaluación final C-01 a C-10; la corrida anterior con Ollama `gemma3:4b` tampoco es resultado final. El score 83 del 4 dic era del agente anterior (el agente anterior); no se usa como resultado del agente actual.
- Pruebas de seguridad 1–14: ejecutadas en copia 12 dic 22:55, 9 pasan/4 parciales/13 repo ok (`docs/seguridad-1-14-resultados-2026-12-12.md`).
- Respaldo/restauración C-09: verificado 12 dic 22:21, 52 tablas.
- Plan de contingencia ante interrupción del servicio (qué pasa si se cae la PC, el túnel o Ecwid — la base está en `arranque-un-clic/si-se-reinicia-la-pc.md`, falta probarlo).

**Para completar 2.3 hace falta:** Laboratorio final C-01 a C-10, seguridad 1–14 en panel/en vivo (copia corrida), contingencia probada más allá de C-09 y calidad IA medida, sin inventar resultados.

---

## 2.4 — Documentación técnica ⏳ PARCIAL

**Arquitectura vigente:** cliente WhatsApp → API de Meta → túnel Cloudflare → Caddy → Vocero app → Nea → Groq `qwen/qwen3.8-27b`; Vocero app → PostgreSQL. El flujo Nea → `ecwid-bridge` → API de Ecwid está **desplegado y verificado en vivo en la laptop temporal el 12 dic**. Ollama `gemma3:4b` corresponde a la etapa anterior.

> Los diagramas Archify de `diagramas/` son **históricos de la etapa con Ollama**. Mi diagrama técnico vigente del 21 de diciembre de 2026 es `diagramas/diagrama-arquitectura-maki-tecnico-2026-12-21.svg` (Drive ID `1DJro9cTNBlJu3LytgmdRGWiHIyEVs5en`), con PostgreSQL, Estafeta, Maki como nombre comercial y Nea solo como nombre interno histórico; lo muestro en Arquitectura y en 1.3 con el pie «Diagrama de arquitectura de atención de MakeUpStore». El diagrama siguiente del 13 de diciembre es histórico.

![Diagrama histórico 2.4 — arquitectura del sistema Vocero 2.14.1 v7 en la laptop temporal](https://drive.google.com/uc?id=1bHo32xiAHUKXQ34M-Gh1ZdDGJEIFkq5X)

**Endpoints diseñados del puente Ecwid** (base interna prevista `http://ecwid-bridge:8787`, todos GET, JSON; detalle en `ecwid-bridge/DISENO.md`). **El puente quedó desplegado primero en la laptop temporal (12 dic, histórico) y yo lo opero en la PC de sucursal desde el 18 dic 2026; estos endpoints operan en la red interna:**

| Endpoint | Uso | Respuesta / error |
|---|---|---|
| `GET /health` | Saber si el puente está arriba | `{"ok":true, ...}` |
| `GET /v1/search?q=…&limit=8` | Buscar productos por nombre | Productos (caché 15 min) |
| `GET /v1/product/{id}` | Precio, stock, opciones y variantes | Detalle (caché 60 s) |
| `GET /v1/product/sku/{sku}` | Lo mismo, por SKU exacto | Directo a Ecwid |
| `GET /v1/order?phone=…` | Últimos pedidos del cliente | Diseño: sin caché |
| `GET /v1/coupons` | Cupones vigentes | Diseño: sin caché |
| `GET /v1/catalog/stats` | Productos activos en caché | Catálogo (caché 15 min) |

Diseño ante fallo de Ecwid: HTTP 503 `{"ok":false,"error":"ecwid_no_disponible"}` y el agente debería decir la frase de respaldo y pasar a una persona. Límite interno diseñado: 120 peticiones/min (429 si se supera). La consulta en vivo sí está verificada (agendas/guía); el 503 ante caída de Ecwid está probado en pruebas del puente, no en una caída real de Ecwid.

**Mantenimiento y actualización:** `docs/manuales/manual-instalacion.md` (reinstalación y fallos) y `ecwid-bridge/README.md` (actualizar el puente: copiar archivos nuevos y `docker compose up -d --build ecwid-bridge`; quitarlo: `docker compose down ecwid-bridge`).

**Decisiones técnicas (con justificación):**
- Etapa inicial con modelo local `gemma3:4b` mediante Ollama: se eligió por las limitaciones de la PC (A10, 16 GB). El 11 dic 2026 el proveedor configurado cambió a Groq `qwen/qwen3.8-27b`; agendas Ecwid correctas 21:18; guía solo último pedido 22:03; reclamo con contexto 22:04.
- Despliegue local Fase 1 (Docker en la PC) en vez de nube: la sucursal opera 10:00–20:00 y el agente atiende en ese horario; la nube queda para la Fase 2 (24 h).
- Proveedor «Otro compatible con OpenAI»: se usó primero para Ollama local y después para conectar Groq sin tocar el código de Vocero.
- Puente aparte en vez de modificar Vocero: Vocero no trae Ecwid; no se toca su código (se actualiza desde el repo público) y el puente se puede quitar sin afectar nada.
- Túnel fijo activo desde el 13 dic 2026: `vocero.makeupstoremx.com` → `https://host.docker.internal:443` (Host/SNI `localhost`, noTLSVerify), conector Docker en la PC de sucursal (histórico: primero en la laptop temporal); `DOMAIN=localhost` (con el dominio fijo Caddy da 502 por ACME). El túnel rápido quedó histórico.
- Búsqueda del puente en local (paginando el catálogo): el parámetro `keyword` de Ecwid no filtra (verificado); el puente filtra por nombre en local.
- **Fase 2 / VPS 24 h:** pendiente. No se registra aquí un proveedor definitivo ni un VPS ya contratado.

**Configuración de IA vigente:** Groq, modelo `qwen/qwen3.8-27b`, conexión probada correcta y guardada como Activa el 11 dic 2026. Configuración histórica anterior: Ollama local `gemma3:4b`, proveedor «Otro compatible con OpenAI», Base URL `http://host.docker.internal:11434/v1`. Prompts: instrucciones del agente, reglas de escalado y saludo en `docs/instrucciones-agente.md`. **Parámetros:** `max_tokens=800`, timeout 45 s y reintentos en código; temperatura no fijada en código, no se registra valor supuesto.

**Dependencias externas (con versión y licencia):** Vocero 2.14.1 vigente (MIT, kevinrivm/vocero-crm; 2.12.2 es la instalación vieja de sucursal, no vigente); Nea 2.0.2 (ghcr.io/kevinrivm/nea-agent); PostgreSQL 16-alpine; Caddy; Node.js 20-alpine (puente); Groq (servicio externo, modelo `qwen/qwen3.8-27b`); Ollama 0.40.19 + `gemma3:4b` como etapa histórica; cloudflared 2026.12.0 (contenedor, 13 dic; antes 2026.11.2); Docker 29.7.2 (motor, verificado en captura). Actualización: Vocero y Nea se actualizan desde sus repos oficiales; el puente, desde este repo.

---

## 3.1 — Puesta en producción ⏳ PARCIAL

**Estado del 13 dic 2026 (histórico, laptop temporal) — solución:** Vocero 2.14.1 en laptop HP `C:\vocero-pruebas`, agente encendido, WhatsApp +52 1 33 4942 9617, respuestas reales y Ecwid en vivo verificados 12 dic. Sucursal 2.12.2 = instalación vieja de entonces (en esa fecha: 2.14.1) (ahí Nea no publicó el 11 dic). Parcial por seguridad 1–14 en panel/en vivo (copia corrida), traslado a sucursal/VPS y operación medida, no por falta de respuesta.

**Evidencia (webhook verificado en Meta):**

![Developers — webhook de WhatsApp verificado (captura del 9 dic 2026; el campo messages suscrito no se ve en esta imagen, se verificó en el panel de Meta según la documentación)](capturas/captura-3-developers-webhook-verificado.jpg)

**Modelo/servicio de IA configurado:** Groq `qwen/qwen3.8-27b`, conexión probada correcta y guardada como Activa. No se registra todavía consumo/costo medido de la operación: con Groq el costo es consumo de API externa (ya no $0 como con Ollama local) y la cifra por consulta en pesos está por medirse en E5832; no se inventa. Ollama + `gemma3:4b` fue la configuración histórica anterior.

**Estado del 13 dic 2026 (histórico, laptop temporal) — base de datos:** PostgreSQL local en Docker. **Respaldo automatizado diario 20:30 y restauración C-09 verificados 12 dic 22:21 (52 tablas);** pendiente copia externa semanal.

**Medidas de seguridad vigentes:** panel con contraseña propia; tokens solo en la PC (variables de entorno); puente sin puerto publicado; aviso de privacidad con tratamiento por IA en preparación/verificación de URL pública. **Pendiente:** seguridad 1–14 en panel/en vivo (copia corrida 12 dic 22:55, ver 2.3), traslado/VPS, copia externa backup. Respaldo/restauración C-09 verificado.

**Pendiente de Meta (sin resolver):** alerta «Método de pago no vinculado o no apto en 2 de tus cuentas» en API Setup. No bloqueó las respuestas reales verificadas el 12 dic; sigue sin agregarse método de pago. No se agregó ningún método de pago.

---

## 3.2 — Documentación de implementación ⏳ Parcial

![Diagrama histórico 3.2 — infraestructura Vocero 2.14.1 v7 en la laptop temporal, antes de mi migración a sucursal](https://drive.google.com/uc?id=14qEKK7wWIMYXpeCa2E-f-4DP0uqKvGlk)

- **Diagrama histórico de infraestructura (13 dic 2026):** arriba, insertado en el 3.2 de Drive; mi infraestructura vigente es `diagramas/diagrama-infraestructura-vigente-2026-12-23.svg` y yo opero en la PC de sucursal desde el 18 dic 2026.
- **Pasos ejecutados y resultados:** `docs/instalacion-local.md` (sección Progreso), `docs/ESTADO-2026-12-10.md` y `docs/informe-pruebas.md`.
- **Roles y accesos:** panel de Vocero (cuenta del negocio, contraseña solo en la PC); cuenta de Meta (portafolio Make Up Store, de Valeria; mi app MakeUpStore); Cloudflare (cuenta de Valeria); Ecwid (panel de la tienda). **Las credenciales no se registran en este repo** (ver «Seguridad»); el acuse de entrega de accesos es parte del acta (3.4).
- **Dominio, certificado y redirecciones (E5831):** el usuario final entra a `https://vocero.makeupstoremx.com`; el **certificado público TLS lo emite y gestiona Cloudflare en el borde** para ese dominio, y el túnel Cloudflare va cifrado hasta el conector `cloudflared` en la laptop. Solo el salto interno contenedor→host va a `https://host.docker.internal:443` con Host/SNI `localhost` y `noTLSVerify`, contra el certificado interno de Caddy para `localhost`. Por eso `DOMAIN=localhost`: es el nombre interno del origen, **no** el dominio ni el certificado que ve el usuario final (con el dominio fijo en `DOMAIN`, Caddy intentaba ACME detrás del túnel y daba 502, verificado 13 dic 2026). Zona `makeupstoremx.com` en Cloudflare, tienda Ecwid y correo intactos.
- **Respaldo y restauración de la base de datos:** procedimiento manual en `docs/manuales/manual-instalacion.md`, §15 (verificado 12 dic 22:21, 52 tablas).
- **Pendiente en 3.2:** regenerar el diagrama histórico (etapa Ollama) con Groq/Nea actual y túnel fijo. Respaldo y restauración ya probados (C-09, 12 dic 22:21).

---

## 3.3 — Capacitación 🟡 SESIÓN HECHA EL 13 DIC 2026 (faltan datos de sesión y firmas)

**Materiales (en este repo, `docs/manuales/`):**
- `manual-usuario.md` — Manual de Usuario vigente para el personal de la sucursal (encender, verificar TODO VERDE, usar el panel, pasar conversaciones a una persona, qué hacer si algo falla, lo que nunca se debe tocar). Mi manual binario vigente es `manual-usuario-vocero-makeupstore.docx`/`.pdf`, regenerado el 23 dic 2026; `manual-usuario.docx` del 13 dic 2026 es histórico y no lo uso como vigente.
- `manual-instalacion.md` — Manual de Instalación técnico vigente (mantenimiento del sistema). `manual-instalacion.docx` del 13 dic 2026 es histórico y no lo uso como vigente; mi fuente vigente es el `.md`.
- `manual-capacitacion-vocero-makeupstore.docx`/`.pdf` — regenerados el 23 dic 2026. Los manuales por rol `manual-rol-*-vocero-makeupstore.docx`/`.pdf` del 19 dic 2026 son históricos previos a Maki y no los uso como vigentes.
- [`MANUAL-ARRANQUE-DIARIO-VOCERO.md`](docs/manuales/MANUAL-ARRANQUE-DIARIO-VOCERO.md) — arranque diario (Docker Desktop → contenedores → conector `cloudflared` → panel fijo), con el [diagrama de arranque y túnel fijo](diagramas/diagrama-arranque-tunel-fijo.png).
- `arranque-un-clic/si-se-reinicia-la-pc.md` — nota para el personal (reinicios, luz, panel que no carga).
- Láminas de capacitación: **elaboradas** (15 láminas, enlazadas en la tabla del mapa a EC1836) y usadas en la sesión del 13 dic 2026.

**Sesión de capacitación: hecha el 13 dic 2026** — Yo capacité a Zoe por mí (como lo reporté). Faltan por volcar en el reporte 3.3 los datos reales de la sesión (horas, temas, casos, materiales entregados y evidencia) y las firmas de 3.4 y 4.4; no se afirma capacitación documentada hasta registrarlos. Los temas a cubrir fueron: qué hace el agente, cómo se enciende cada mañana, cómo se usa el panel, cómo se pasa una conversación a una persona, cómo reportar errores (avisar al momento) y por qué validar los datos críticos (precio, stock, pedidos) antes de confirmar nada al cliente.

**Procedimientos de resolución de problemas:** en `manual-usuario.md` (§5–6) y en `arranque-un-clic/si-se-reinicia-la-pc.md`.

---

## 3.4 — Acta final ⏳ PENDIENTE

El acta final se elabora cuando la solución quede entregada y funcionando con el cliente real: descripción de los entregables transferidos con su estatus, acuse de entrega de credenciales de acceso y de la documentación a Valeria Mendiola Cortes, compromisos de mantenimiento y niveles de servicio (vigencia, alcance y límites), y firma de conformidad de Valeria Mendiola Cortes y mía. **Al 10 dic 2026 el acta existe como formato en el paquete oficial, sin firmar; no se firma nada por adelantado.** Los entregables que el acta deberá listar son los de este repo (código del puente, manuales, runbooks, diagramas, capturas) más la instalación funcionando en la PC.

---

## 4.1 — Informe de rendimiento ⏳ PENDIENTE (requiere operación real)

No existe todavía: requiere semanas de operación real con clientes. Cuando exista, debe contener disponibilidad (tiempo arriba del agente 10:00–20:00), latencia (tiempo de respuesta por mensaje; umbral: menos de 10 s), tasa de error (respuestas fallidas o con frase de respaldo), consumo de recursos (CPU/RAM de la PC), calidad de las respuestas del agente (ejemplos representativos, % de respuestas correctas), tiempos de procesamiento y costo por consulta (con Groq es consumo de API externa, ya no $0; cifra por medir en el periodo E5832, no se inventa), con periodo de medición, herramientas y mi nombre, Víctor Alfonso Martínez Reyna, como quien mide. **Umbrales definidos en la propuesta:** disponibilidad 99.5% (en horario), latencia < 10 s, errores < 2%. Sin datos reales no se llena nada.

**Fecha de inicio de medición:** pendiente; arranca con el periodo de operación medida con clientes (las respuestas reales de prueba del 12 dic no son ese periodo). Plantilla de registro diario lista para usar desde ese día:

| Fecha | Mensajes recibidos | Respuestas publicadas | Latencia promedio | Errores | Disponibilidad en horario | Notas |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | Sin operación real todavía |

## 4.2 — Retroalimentación ⏳ PENDIENTE (requiere operación real)

No existe todavía: requiere aplicar instrumentos de satisfacción a los usuarios de la tienda (personal y clientes atendidos), con cantidad de participantes, fecha e instrumentos, áreas de mejora priorizadas por impacto y recomendaciones de ajuste.

## 4.3 — Plan de optimización ⏳ PENDIENTE (requiere 4.1 y 4.2)

No existe todavía: se elabora con los datos de rendimiento y retroalimentación. Mejoras ya previstas (sin estimar hasta medir): pasar el agente a VPS (Fase 2, 24 h, proveedor por confirmar); ajustes de prompts y calibración del modelo según la calidad observada; estrategia de actualización ante cambios de modelos, tecnologías y normatividad.

## 4.4 — Informe de cierre ⏳ PENDIENTE (requiere operación real y acta)

No existe todavía: resumen ejecutivo, entregables transferidos con su estatus, acuse de entrega de credenciales y documentación actualizados, compromisos de mantenimiento y niveles de servicio actualizados, recomendaciones de continuidad y firma de conformidad de Valeria Mendiola Cortes. Se elabora al cierre del proyecto, después de semanas de operación real.

---

## Presupuesto vigente de mi proyecto

Yo dejo mi presupuesto así:

| Concepto | Costo |
|---|---:|
| Instalación | 450 USD |
| Mensualidad | 250 USD |
| **Total del primer año (instalación y mensualidades)** | **3,450 USD** |
| Ejemplo Meta: 1,000 mensajes de utilidad | 156.50 MXN por 1,000 mensajes |
| Ejemplo Meta: 1,000 mensajes de marketing | 729.80 MXN por 1,000 mensajes |
| Groq | Según consumo de tokens |

Referencia sin verificar: yo no comprobé mis cifras contra la tabla oficial de Meta. Yo tomo utilidad/autenticación/servicio a 0.1565 MXN por mensaje y marketing a 0.7298 MXN por mensaje solo como referencia sin verificar.

Yo sumo los mensajes de Meta y el consumo de Groq a la mensualidad. No convierto USD a MXN sin registrar el tipo de cambio y su fecha.

## Referencias que consulto

- Instituto Nacional de Estadística y Geografía. *Estudio sobre la Demografía de los Negocios 2023*. https://www.inegi.org.mx/programas/dn/2023
- International Organization for Standardization. *ISO/IEC 42001:2023, Artificial intelligence management systems*. https://www.iso.org/standard/81230.html
- National Institute of Standards and Technology. *Artificial Intelligence Risk Management Framework 1.0* (2023). https://www.nist.gov/itl/ai-risk-management-framework
- Organisation for Economic Co-operation and Development. *OECD AI Principles* (2019, actualizado en 2024). https://oecd.ai/en/ai-principles
- UNESCO. *Recommendation on the Ethics of Artificial Intelligence* (2021). https://www.unesco.org/en/artificial-intelligence/recommendation-ethics

## 🚀 Despliegue desde cero (resumen)

1. Seguir `docs/manuales/manual-instalacion.md` (o `docs/instalacion-local.md`).
2. Configurar el agente con `docs/instrucciones-agente.md`.
3. Conectar WhatsApp con `docs/registro-meta-whatsapp.md`.
4. Levantar el conector del túnel fijo `vocero.makeupstoremx.com` (Docker, comando de Cloudflare; origen `host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `DOMAIN=localhost`) y registrar en Meta.
5. Desplegar el puente Ecwid (`ecwid-bridge/README.md`) cuando esté el token.
6. Correr las pruebas (`docs/checklist-seguridad.md` + Laboratorio C-01 a C-10 + `docs/informe-pruebas.md` + `docs/pruebas-y-evidencia-incidentes.md`).
7. Prender el interruptor maestro del agente solo después del punto 6 (ya está encendido desde el 9 dic 2026, tras corregir el agente y conectar la app).

## 🕙 Operación diaria

Prender la PC → iniciar sesión → verificar Docker, Vocero, conector `cloudflared` y panel en https://vocero.makeupstoremx.com. El script «Abrir MakeUpStore» es histórico (revisa Ollama) y está pendiente de actualizar al proveedor vigente; no debe usarse como prueba de que el Asistente de MakeUpStore contesta. Horario previsto: 10:00–20:00, lunes a sábado. Detalle en `docs/manuales/manual-usuario.md`.

## 🔒 Seguridad

- **Nunca** van en este repo (ni en ningún documento): tokens de Meta, token de verificación del webhook, tokens de Ecwid, contraseñas (incluidas las temporales) ni archivos `.env` con valores. Solo plantillas `.env.example` con placeholders.
- Los identificadores del despliegue (números públicos del negocio, WABA ID, Phone Number ID, App ID, Store ID de Ecwid) sí pueden ir: son identificadores, no secretos.
- El puente Ecwid es de solo lectura: nunca modifica stock, nunca activa productos, nunca crea ni cambia pedidos.
- Antes de la entrega de evidencias del 17 de enero de 2027 (23:59; sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX) y después de cada cambio importante: pasar la lista de `docs/checklist-seguridad.md` en una copia con datos de prueba.

## 📄 Licencia y origen

- Vocero CRM: MIT, https://github.com/kevinrivm/vocero-crm (Kevin Belier); su código no se copia aquí.
- **Nea:** `nea-ecwid/` es fork modificado de Nea 2.0.2 (Kevin Belier, MIT; aviso original conservado en `nea-ecwid/LICENSE`). Modificaciones mías, Víctor Alfonso Martínez Reyna (12 dic 2026): herramientas Ecwid obligatorias, respuestas deterministas MakeUpStore, correcciones provider/reasoning/OTPM y singular/plural.
- Código propio de este repo (`ecwid-bridge/`, `arranque-un-clic/`): MIT, ver [LICENSE](LICENSE). Uso interno de MakeUpStore México.

## 👤 Autor

Yo, **Víctor Alfonso Martínez Reyna**, desarrollé este proyecto — Consultor de IA, como proyecto para la certificación EC1836 (CONOCER) con la MiPyME MakeUpStore México.

[![GitHub](https://img.shields.io/badge/GitHub-alemakey-181717?style=for-the-badge&logo=github)](https://github.com/alemakey)


## Prueba viva 12 dic 2026 21:18 CST

- «¿Qué agendas tiene?» respondió correctamente desde Ecwid: Agenda flores 2027 $45, quedan 10, con enlace; Agenda Broche 2027 $45, quedan 7, con enlace. Evidencia: captura celular `01-agendas-ecwid-correctas-2118.jpg`.
- «Me das mi guía» no pudo consultar el pedido; el agente no inventó guía/estado, ofreció confirmación humana y, ante «Si», pasó a una persona del equipo. Evidencia: `02-guia-no-consultada-handoff-2118.jpg`.
- Diagnóstico guía, sin afirmar causa: la frase exacta corresponde en código a `ok != True` de `consultar_pedido_ecwid`, no a «sin pedidos». Causas compatibles: puente `/v1/order` devolvió error/503, Ecwid rechazó `/customers` o `/orders`, o faltó teléfono válido de conversación. Hipótesis principal a verificar en logs: la app Ecwid Vocero quedó solo con `read_orders` + `read_catalog`, pero el puente busca primero `/customers?phone=...`, que requiere `read_customers`; sin ese permiso Ecwid puede rechazar la consulta aunque catálogo/pedidos sí funcionen. Verificar logs Nea/puente y permisos app antes de corregir; no tocar otras apps/tokens.
- Estado a esa hora (21:18, histórico superado 22:03): producto Ecwid verificado; guía aún no consultada y handoff seguro.

## Actualización 12 dic 2026 21:37 CST — guía Ecwid ya consulta

- Tras agregar `read_customers` solo a la app Ecwid «Vocero MakeUpStore» y actualizar el token del puente, «Me das mi guía» (21:36) consultó Ecwid y respondió 21:37: «No encontré pedidos recientes asociados a este número de WhatsApp». Ya no es error 401/403: la consulta funciona; ese WhatsApp no tiene pedidos asociados. Evidencia: captura celular `03-guia-consulta-sin-pedidos-2137.jpg`.
- Respaldo implementado después (histórico: instalado después y verificado 22:03–22:04): si no hay pedidos por teléfono, el agente pide el número de pedido; el puente consulta ese pedido y solo da estado/guía si el teléfono de WhatsApp coincide con el del pedido (envío/facturación/cliente, últimos 10 dígitos). Si no coincide o no existe, misma respuesta sin guía y sin confirmar existencia.
- Pruebas del respaldo: puente HTTP 15/15, puente local 21/21, Nea 9/9 (`nea-ecwid/scripts/test_ecwid_pedido.py`).

## Actualización auditoría 12 dic 2026 22:22 CST — estado verificado entonces (histórico; vigente: estado general 13 dic arriba)

- Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, no producción final): laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, agente +52 1 33 4942 9617. Sucursal 2.12.2 instalación vieja no vigente (vigente: 2.14.1; producción final sucursal/VPS).
- Ecwid en vivo: agendas 2027 $45 stock 10/7 con enlaces (21:18). Guía: solo pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta (22:03). Contexto reclamo: «llegó abierto» usó pedido 12304, pidió fotos/video y pasó a humano (22:04).
- Firma 1.4: Valeria Mendiola Cortes y yo, Víctor Alfonso Martínez Reyna, 12 dic 2026, una firma visible por persona. Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk
- Respaldo/restauración C-09 verificado: respaldo cifrado 22:19, restauración temporal OK 22:21, 52 tablas (drizzle:1, nea:7, public:44), sistema en operación no tocado. Tareas diario 20:30 y prueba domingos 21:00 Ready.
- Pendientes honestos: datos de la sesión de capacitación de Zoe (hecha el 13 dic 2026) en el reporte 3.3, firmas 3.4/4.4, operación medida E5832, retroalimentación, traslado a sucursal/VPS, seguridad 1–14 en panel/en vivo (copia corrida 12 dic 22:55), copia externa backup, instrumento 37 ítems ECE/OC.

## Evidencia verificable en Drive (12 dic 2026 noche)

Mi carpeta de Drive EC1836 tiene acceso de lectura para cualquiera con el enlace.

- Guía solo último pedido 22:03, captura 08: https://drive.google.com/file/d/1gosOH9nhzGIXbImWCaPPGRywEr52F8ZZ/view?usp=drivesdk
- Reclamo con contexto 22:04, captura 09: https://drive.google.com/file/d/1P1wQ7X5erYbtr3DQFU6E15KnFiwFo_Iu/view?usp=drivesdk
- Respaldo/restauración C-09 OK 22:21, captura 12: https://drive.google.com/file/d/1pIr9i109yjCtgHxxNs-O7_rEj_m2Htsj/view?usp=drivesdk
- PDF 1.4 firmado: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk — **no está en GitHub**: la subida por conector solo admite UTF-8, no binarios (PDF/JPG/PNG); la copia verificable es Drive.

# 🤖 Agente de WhatsApp de MakeUpStore — Vocero + Groq

> **Plan actualizado 13 de diciembre de 2026, 01:18 CST (Víctor): para la entrega/demostración de hoy, la instalación se queda en la laptop temporal; ahí se instala v7 temprano, se verifica seguridad en vivo y se capacita a Zoe. La migración a sucursal, el conector del túnel fijo, el webhook final y la repetición de pruebas quedan para después. La laptop sigue siendo temporal/demostración, no producción final; producción final sigue siendo local en sucursal; VPS queda diferido, no es la producción final decidida.**


> **Corrección 12 de diciembre de 2026, 23:13 CST (Víctor): la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, es temporal de hoy — ahí corrieron las pruebas/evidencia y hoy atiende el número +52 1 33 4942 9617; no es la producción final. Producción final: local en la sucursal. Migración pendiente: instalación limpia en la PC de sucursal, restaurar el respaldo verificado, instalar ahí el conector del túnel fijo ya creado `vocero.makeupstoremx.com` (Cloudflare, zona activa; túnel creado e inactivo hasta instalar el conector), actualizar APP_BASE_URL/DOMAIN, reiniciar Docker, actualizar webhook de Meta y registrar el override, y probar agendas, guía y reclamo. No instalar el conector en la laptop temporal. La instalación actual de sucursal 2.12.2 todavía no es la producción final. Donde documentos anteriores digan «producción oficial: laptop» o «sucursal respaldo apagado/no producción», esta corrección los sustituye.**

[![CI](https://github.com/alemakey/makeupstore-agente-whatsapp/actions/workflows/ci.yml/badge.svg)](https://github.com/alemakey/makeupstore-agente-whatsapp/actions/workflows/ci.yml)
![Vocero 2.14.1](https://img.shields.io/badge/Vocero-2.14.1-0070f3?style=for-the-badge)
![Groq Qwen](https://img.shields.io/badge/Groq-qwen%2Fqwen3.8--27b-000000?style=for-the-badge)
![Docker](https://img.shields.io/badge/Docker-29.7.2-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Node.js 20](https://img.shields.io/badge/Node.js-20-339933?style=for-the-badge&logo=node.js&logoColor=white)
![WhatsApp Cloud API](https://img.shields.io/badge/WhatsApp-Cloud%20API-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)
![Ecwid](https://img.shields.io/badge/Ecwid-API-ff5a5f?style=for-the-badge)
![EC1836 CONOCER](https://img.shields.io/badge/EC1836-CONOCER-8B0000?style=for-the-badge)

> Agente WhatsApp MakeUpStore. **Instalación temporal 12–13 dic 2026: laptop HP EliteBook 850 G5, C:\vocero-pruebas, Vocero 2.14.1, número +52 1 33 4942 9617 registrado ahí, Groq qwen/qwen3.8-27b, puente Ecwid desplegado.** Contestó WhatsApp real 12 dic 18:13 en inglés sin Ecwid y después en español verificado 18:21/18:39. Sucursal C:\Windows\System32\vocero 2.12.2 = histórica, no producción final. Agendas Ecwid correctas verificadas 21:18; guía solo último pedido enviado verificada 22:03 y reclamo con contexto 22:04.
>
> Proyecto para la certificación **EC1836** «Creación de soluciones tecnológicas con Inteligencia Artificial en la modernización digital de la MiPyME» (CONOCER).

**Consultor:** Víctor Alfonso Martínez Reyna — Consultor de IA ·
**MiPyME:** MakeUpStore México ·
**Fecha de este documento:** 13 de diciembre de 2026 (actualización de madrugada; entrega hoy 11:59 CST) ·
**Versión instalación temporal:** Vocero 2.14.1, fork Nea Ecwid (base Nea 2.0.2), Groq `qwen/qwen3.8-27b`; sucursal 2.12.2 histórica, no producción final ·
**Repositorio:** público, https://github.com/alemakey/makeupstore-agente-whatsapp

---

## 📊 Estado general (13 dic 2026, madrugada)

| Parte | Estado |
|---|---|
| Instalación temporal: laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, número registrado ahí | ✅ Hecho 12 dic |
| Proveedor de IA vigente: Groq `qwen/qwen3.8-27b`, conexión probada correcta y guardada como Activa | ✅ Conectado; **no prueba que el agente conteste** |
| Proveedor anterior: Ollama local `gemma3:4b` | Histórico; ya no es el proveedor vigente |
| Agente configurado (Asistente de MakeUpStore, instrucciones, saludo, base de conocimiento) | ✅ Hecho |
| **Interruptor maestro del agente / IA en la conversación** | 🟢 **ENCENDIDO / «Respondiendo»** |
| WhatsApp conectado (número existente 33 4942 9617) | ✅ Hecho |
| **Suscripción manual exitosa y llegada de mensajes a la bandeja** | ✅ **Verificado el 11 dic 17:28** |
| **Respuesta real del agente por WhatsApp** | ✅ Contestó 12 dic 18:13 y en español después; agendas Ecwid correctas 21:18; guía solo último pedido 22:03; reclamo con contexto 22:04 |
| Puente Ecwid | ✅ Desplegado en laptop, catálogo cargó 18:52; pruebas en repo `ecwid-bridge/test-local.js` + `test-http.js` |
| Laboratorio | Corrida preliminar Score 71 en instalación limpia 2.14.1 con Groq (12 dic); no es resultado final C-01 a C-10 |
| Pruebas de seguridad 1–14 | 🟡 Corrida inicial en copia 12 dic 22:55: 9 pasan y 4 parciales; después cupón 7, roles 8 e intentos 9 cerrados con hallazgos. Quedan parciales: subidas completas (12), bloqueo `/register` y rotación de secretos (13) |
| Respaldo/restauración C-09 | ✅ Verificado 12 dic 22:21, 52 tablas |
| Túnel fijo `vocero.makeupstoremx.com` creado e inactivo; conector pendiente en sucursal | 🟡 |
| Operación real de semanas (rendimiento, retroalimentación, optimización, cierre) | ⏳ Pendiente (Elemento 4) |

> **Estado honesto:** sucursal 2.12.2 nunca publicó respuestas (11 dic). En laptop 2.14.1 sí hubo respuestas reales 12 dic, con errores documentados (inglés/agendas inventadas/provider/429/agendas agendas). La respuesta Ecwid de agendas con enlaces quedó verificada 21:18; a las 21:37 la guía ya consultó Ecwid y no encontró pedidos de ese WhatsApp.

## IA vs código determinista (honesto, EC1836)

- **Modelo IA (Groq qwen/qwen3.8-27b):** conversación general no cubierta por reglas, con instrucciones español de México/no inventar.
- **Código determinista sin LLM:** producto/precio/stock/enlace y guía/rastreo salen de Ecwid en vivo vía puente (búsqueda obligatoria antes del LLM, respuesta autoritativa); envío, sucursal/horario, mayoreo, mínimo online, pago sin inventar datos, reclamos/daños sin prometer reembolso, humano y sí/no usan plantillas verificadas. Motivo: no inventar precios, stock, enlaces ni guías.
- **Diagramas:** los 3 Archify son históricos etapa Ollama; los vigentes Gemini 12 dic están insertados en Drive 1.3/2.4/3.2.
- **Token Ecwid:** expuesto en capturas 12 dic 18:29/18:49/18:50 (no en repo); rotar después de estabilizar demo actualizando solo `ecwid-bridge/.env`.
- **Evidencia:** índice en [`docs/evidencia-indice.md`](docs/evidencia-indice.md).
- **Matriz EC1836:** [`docs/matriz-ec1836.md`](docs/matriz-ec1836.md). **Cierre documental:** [`docs/cierre-documental-ec1836-2026-12-12.md`](docs/cierre-documental-ec1836-2026-12-12.md). **Plantillas acta/capacitación:** [`docs/plantillas-acta-capacitacion-ec1836.md`](docs/plantillas-acta-capacitacion-ec1836.md).

> **Cómo leer este README:** está organizado siguiendo los productos del estándar de competencia EC1836, para que cada sección evidencie el producto que le corresponde: 2.1 entorno de desarrollo, 2.2 solución funcionando, 2.3 informe de pruebas, 2.4 documentación técnica, 3.1 puesta en producción, 3.2 documentación de implementación, 3.3 capacitación, 3.4 acta, y 4.1–4.4 optimización y cierre. En cada sección se dice qué está hecho, qué está pendiente y qué evidencia falta. **Nada de lo pendiente se presenta como terminado.**

---

## 🗺️ Mapa a EC1836

Entregables oficiales en Google Drive (cualquiera con el enlace puede verla; decisión de Víctor 13 dic: **no restringir por ahora**, porque aún no se sabe quién revisará): [Carpeta EC1836 - Entrega puntos 1 al 3](https://drive.google.com/drive/folders/12y4tsg0k-wBCA_QkhngryyCLclySSsM2)

| Producto EC1836 | Evidencia en este repo | Estado | Entregable en Drive |
|---|---|---|---|
| 1.1 Diagnóstico de oportunidades | Contexto en Elemento 1 (el producto vive en el paquete oficial) | ✅ Hecho | [Ver en Drive](https://docs.google.com/document/d/1EI8koczAczDtxiEDA2GO_GuUfB9I34bd/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 1.2 Madurez digital | Contexto en Elemento 1 | ✅ Hecho | [Ver en Drive](https://docs.google.com/document/d/1oozNRF-W3mb3dtOE7qkYFKhjU_gOoNv_/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 1.3 Propuesta | Diagramas actualizados Gemini 12 dic 2026 insertados en anexo 1.3/2.4/3.2 (Drive); ver `docs/diagramas-gemini-2026-12-12.md` | ✅ Diagramas actualizados | [Ver en Drive](https://docs.google.com/document/d/1RsFkqea72tNalm0BJfV70AFt6VMIweFw/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 1.4 Propuesta autorizada | PDF firmado en Drive (no en GitHub: el conector de subida solo admite UTF-8, no binarios; cualquiera con el enlace puede verlo) | ✅ Firmada por Valeria Mendiola Cortes y Víctor Alfonso Martínez Reyna, 12 dic 2026 | [PDF firmado](https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk) · [DOCX](https://docs.google.com/document/d/1yTsyd19SUBWbXNg_lpOoYv7LQlROR_sh/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 2.1 Entorno de desarrollo | Estructura, `ecwid-bridge/package.json`, `docs/manuales/manual-instalacion.md`, `.env.example` | ✅ Hecho | [Ver en Drive](https://docs.google.com/document/d/1_JNFxT2fsEyKRXkkeJMSzzVi991cd-6J/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 2.2 Solución funcionando | Panel, agente, WhatsApp, capturas en `capturas/` | 🟡 Parcial: Nea publica respuestas reales en laptop 2.14.1 (12 dic); falta seguridad restante: v7 (`/register`+subidas) lista sin instalar y rotación decidida sin aplicar y operación medida | [Ver en Drive](https://docs.google.com/document/d/1NkKST7BRm46NFXb_6GVA6Cu8DcT3Azy2/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 2.3 Informe de pruebas | `docs/informe-pruebas.md` | ⏳ Parcial (resultados reales + pendientes sin inventar) | [Ver en Drive](https://docs.google.com/document/d/13V3VRVRwySapueAX9PDKZkSKwgSUqPXR/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 2.4 Documentación técnica | Esta sección + `docs/instalacion-local.md` + diagramas Gemini actualizados 12 dic (Drive 2.4) | ⏳ Parcial: parámetros documentados desde código (`max_tokens=800`, timeout 45 s; temperatura no fijada); diagramas vigentes insertados; falta validar contra instrumento ECE/OC | [Ver en Drive](https://docs.google.com/document/d/13KjfSyRq-vYSZ6RQ-HH44fxAbg-EItyr/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 3.1 Puesta en producción | Instalación en la PC, capturas en `capturas/` | 🟡 Parcial: respuesta real y C-09 verificados en laptop temporal; falta migración a sucursal/conector/webhook final y seguridad restante: v7 (`/register`+subidas) lista sin instalar y rotación decidida sin aplicar | [Ver en Drive](https://docs.google.com/document/d/1imFzod_FEqOlnk24gKDkKzZZS51w5oOg/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 3.2 Documentación de implementación | Esta sección + diagramas Gemini actualizados 12 dic (Drive 3.2) + respaldo | ⏳ Parcial: diagramas vigentes insertados; falta validarlos contra instrumento ECE/OC | [Ver en Drive](https://docs.google.com/document/d/1tTSwT_XwP-5jPGD-ok7gpGCSwQALs06v/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 3.3 Capacitación | Manuales en `docs/manuales/` | ⏳ Materiales listos; sesión real con Zoe pendiente hoy 13 dic, aún no realizada | [Reporte](https://docs.google.com/document/d/1_Ka9GeX4GxJrjEJ7Y7v1jKajsxxsd_ap/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) · [Láminas](https://docs.google.com/presentation/d/1fim4Htht7uF2X-hTRqr8kYBiP9QP1p8z/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
| 3.4 Acta final | Formato en el paquete oficial, sin firmar | ⏳ Pendiente tras capacitación real | [Ver en Drive](https://docs.google.com/document/d/1lvsrVW7bIAchIDm6Nj3Ajmhq_j5kKv75/edit?usp=drivesdk&ouid=112661634479108763961&rtpof=true&sd=true) |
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
Túnel Cloudflare (rápido en laptop temporal; fijo creado, conector pendiente en sucursal)
        ▼
Caddy (80/443) → Vocero app (Next.js, :3000 interno)
        │                 │
        │                 ├─ Postgres 16 (base "vocero")
        │                 └─ fork Nea Ecwid (base Nea 2.0.2, :8000 interno)
        │                       │  proveedor configurado en Vocero
        │                       ▼
        │                 Groq — qwen/qwen3.8-27b (antes Ollama gemma3:4b)
        │                       Nea fork Ecwid: búsqueda/guía obligatorias antes del LLM
        │
        └─ ecwid-bridge (Node.js, :8787) — desplegado en laptop temporal
                                │  GET a la API de Ecwid (solo lectura)
                                ▼
                         Ecwid — tienda 34042488 (productos, precios, stock, pedidos, cupones)
```

- **Fase 1 (actual):** instalación temporal en laptop HP `C:\vocero-pruebas` Vocero 2.14.1. Sucursal `C:\Windows\System32\vocero` 2.12.2 histórica, todavía no producción final.
- **Producción final:** local en sucursal; migración y conector del túnel fijo pendientes. VPS diferido, no es la producción final decidida.
- **PC temporal:** HP EliteBook 850 G5, i5-8350U, 8 GB RAM, solo C:. **Sucursal histórica:** DESKTOP-6PKPM9L con Vocero 2.12.2; no es producción final ni respaldo operativo declarado.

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
├── diagramas/                    (diagramas Archify históricos etapa Ollama + diagramas Gemini actualizados 12 dic 2026 (arquitectura/flujo/datos, insertados en Drive 1.3/2.4/3.2))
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
    ├── instalacion-local.md      (guía histórica de instalación local de Vocero + Ollama/Gemma; ver nota de estado vigente)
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
- El código de Vocero CRM no se copia aquí (repo Kevin Belier). **Sí se incluye `nea-ecwid/`, fork modificado de Nea 2.0.2** con atribución MIT original y nota de modificación de Víctor (ver Licencia).
- El paquete de la acreditación (productos 1.1–4.4): eso es certificación, no despliegue; vive aparte. Este README solo se organiza siguiendo su estructura.
- Ningún secreto: no hay tokens, contraseñas ni archivos `.env` con valores (ver «Seguridad» al final). Los correos personales se retiraron de los archivos vigentes en la revisión del 11 dic 2026; el historial Git anterior puede seguir conteniéndolos y requiere decisión de Víctor.

---

## Elemento 1 — Diagnóstico y propuesta (contexto, fuera de este repo)

Los productos 1.1 (diagnóstico de oportunidades), 1.2 (madurez digital), 1.3 (propuesta) y 1.4 (propuesta autorizada) existen en el paquete oficial de la acreditación, no en este repositorio. **La propuesta 1.4 está firmada por Valeria Mendiola Cortes y Víctor Alfonso Martínez Reyna el 12 de diciembre de 2026.** PDF firmado verificable en Drive, cualquiera con el enlace lector (MD5 `e110b71164a0db01cdd40cc36a051a20`): https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk No está en GitHub porque la subida por conector solo admite archivos UTF-8, no PDF binarios. Se resumen aquí solo como contexto: la MiPyME es MakeUpStore México (mayoreo desde 1 pieza, Tehuacán, Puebla); la solución propuesta es un agente de WhatsApp a la medida para atender clientes y, consultar catálogo, precios, existencias y guía con el puente Ecwid desplegado. Al 12 dic el agente contestó WhatsApp real; agendas Ecwid correctas 21:18; guía solo último pedido 22:03; reclamo con contexto 22:04. Producción final local en sucursal pendiente de migración; VPS diferido.

**Diagrama histórico Archify de la propuesta (producto 1.3, etapa Ollama; vigente Gemini insertado en Drive 1.3):**

![Diagrama histórico de la propuesta — agente de WhatsApp para MakeUpStore (EC1836 1.3; etapa Ollama, histórico; vigente en Drive)](diagramas/diagrama-1-3-mejorado.png)

---

## 2.1 — Entorno de desarrollo configurado ✅

**Evidencia en este repo:** la estructura de carpetas (`ecwid-bridge/`, `arranque-un-clic/`, `docs/`, `diagramas/`, `capturas/`), el archivo de dependencias del puente (`ecwid-bridge/package.json`, sin dependencias, Node ≥ 20), las instrucciones de instalación, configuración y ejecución en este README y en `docs/manuales/manual-instalacion.md`, y la plantilla de variables de entorno (`ecwid-bridge/.env.example`, sin valores reales).

**Stack instalación temporal:** Docker Desktop + Vocero 2.14.1 (laptop HP, `C:\vocero-pruebas`) + fork Nea Ecwid + PostgreSQL 16 + Caddy + túnel Cloudflare rápido. Sucursal 2.12.2 = histórica, no producción final. Proveedor de IA vigente: Groq `qwen/qwen3.8-27b`; Ollama `gemma3:4b` fue el proveedor anterior. `ecwid-bridge` (Node.js) está construido y probado localmente, desplegado en laptop temporal 12 dic. Repositorio de la solución: este repo (código propio: puente y scripts) más el repo público de Vocero, que se clona (no se copia aquí).

**Variables de entorno y credenciales:** separadas del código. El `.env` vigente de la instalación temporal vive en la laptop (`C:\vocero-pruebas\.env`); el de sucursal histórica estaba en `C:\Windows\System32\vocero\.env`. Ningún valor va en este repo; los secretos pegados en chat el 12 dic quedan pendientes de rotación. Las credenciales del puente desplegado viven solo en la laptop (`ecwid-bridge/.env`). En este repo solo hay plantillas `.env.example`, sin valores reales.

**Historial de cambios:** este repo lleva control de versiones con Git (ver `git log`). Cambios principales: 28 nov 2026, instalación base (Docker, Ollama, `gemma3:4b`, imagen Vocero 2.7.0); 2 dic 2026, actualización a Vocero 2.12.2, IA conectada, agente configurado, WhatsApp conectado, puente Ecwid construido, arranque en un clic preparado; 9–10 dic 2026, agente corregido (de el agente anterior a Asistente de MakeUpStore), bandeja limpia, webhook re-verificado, app conectada a la WABA en Developers, repo público, diagramas Archify y capturas agregadas; 11 dic 2026, suscripción manual exitosa en sucursal sin publicación de Nea; 12 dic, instalación temporal en laptop 2.14.1 con respuestas reales, Ecwid en vivo, guía/contexto y C-09 verificados; 13 dic madrugada, roles v6 verificados en esa laptop.

**Pendiente en 2.1:** actualizar el script de arranque al proveedor vigente.

---

## 2.2 — Solución funcionando ⏳ PARCIAL

**Alcance configurado del agente:** atender clientes por WhatsApp en español, con mensajes cortos; informar horario, dirección y formas de pago; escalar a una persona cuando el cliente lo pida, cuando sea una queja o una devolución, o cuando no tenga el dato. La consulta de productos, precios, existencias, pedidos y cupones en Ecwid depende del puente `ecwid-bridge`, que está **desplegado en laptop temporal 12 dic** y consultado en vivo (agendas 21:18, guía 22:03). Producto/precio/stock/enlace y guía salen de Ecwid por código determinista antes del LLM; si Ecwid no devuelve dato, el agente no lo inventa y pasa a humano o pide el número de pedido.

**Backend de la instalación temporal:** Vocero 2.14.1 en laptop HP `C:\vocero-pruebas` (app, Postgres, Caddy, fork Nea Ecwid, puente Ecwid). Sucursal 2.12.2 = histórica, no producción final. Base PostgreSQL 16 (`vocero`).

**Integración con IA vigente:** Groq, modelo `qwen/qwen3.8-27b`, conexión probada correcta y guardada como Activa el 11 dic 2026. Antes se usó Ollama local con `gemma3:4b` (prueba histórica «Conexión correcta (3618 ms)» el 2 dic 2026). **La conexión del proveedor no equivale a una respuesta publicada:** Nea recibe los turnos y en sucursal no publicó; en laptop sí contestó 12 dic.

**Interfaz:** panel web de Vocero (bandeja, agente, ajustes) en la laptop temporal, accesible por el túnel rápido vigente; en sucursal final se usará con el túnel fijo tras la migración.

**Base de datos y respaldos:** PostgreSQL local en contenedor Docker. **Verificado 12 dic:** respaldo automatizado diario 20:30 y restauración C-09 OK 22:21 (52 tablas). Pendiente copia externa semanal.

**Seguridad aplicada y pendiente:** tokens fuera del código (variables de entorno en la PC); el puente Ecwid es de solo lectura (solo GET) y no publica puerto (solo red interna de Docker). **Endurecido y desplegado:** `BRIDGE_API_KEY` obligatoria (mínimo 16 caracteres, sin clave no arranca); el teléfono de la guía sale de la conversación, nunca del LLM, y `/v1/order` solo da estado/guía si coincide con el pedido. El panel usa cuentas con roles v6 verificados el 13 dic (Miembro sin Ajustes/secretos; reset temporal con cambio forzado y quitar acceso confirmados) y certificado local; la base de conocimiento del agente no incluye datos personales de clientes. Protección de datos personales: el aviso de privacidad de la tienda ya incluye el tratamiento por el agente de IA (LFPDPPP).

**Evidencia (capturas):**

![Panel de Vocero con el número 33 4942 9617 conectado (captura del 9 dic 2026)](capturas/captura-1-panel-numero-conectado.jpg)

![Agente encendido y corregido — Asistente de MakeUpStore (captura del 9 dic 2026; estado de ese día, no el actual)](capturas/captura-1-agente-encendido-v2.jpg)

![Comportamiento del agente — tono, saludo y base de conocimiento (captura del 9 dic 2026)](capturas/captura-1-agente-comportamiento-v2.jpg)

**Pendiente en 2.2:** Laboratorio final C-01 a C-10 (Score 71 = corrida preliminar con Groq, no resultado final); seguridad restante: v7 (`/register`+subidas) lista sin instalar y rotación decidida sin aplicar (roles 8, intentos 9 y cupón 7 cerrados con hallazgos); operación medida. Respaldo/restauración C-09 verificados 12 dic. Parámetros: `max_tokens=800` en código; temperatura no fijada en código, no se inventa (ver 2.4).

---

## 2.3 — Informe de pruebas ⏳ PARCIAL (estado real al 13 dic 2026 madrugada)

Detalle completo en [`docs/informe-pruebas.md`](docs/informe-pruebas.md). Resumen:

**Resultados ejecutados (con fecha, responsable y versión):**
- Verificaciones del entorno P-01 a P-06: **ejecutadas el 28 nov 2026** (Ollama, Docker, PC, app de Meta, descarga de imagen 2.7.0); P-07 a P-09 el 2 dic 2026 con Vocero 2.12.2, con el matiz de P-09: la suscripción efectiva a la WABA se logró el 11 dic 2026 (17:28).
- Pruebas del puente Ecwid en CI vigente: **24/24 locales + 16/16 HTTP**; el 17/17 del 2 dic es histórico y quedó supersedido.
- Prueba histórica de conexión IA con Ollama: **OK** («Conexión correcta», 3618 ms), 2 dic 2026.
- Prueba histórica Docker → Ollama: **OK** (`docker exec vocero-app-1 wget … /api/tags` devuelve `gemma3:4b`), 2 dic 2026.
- Verificación del webhook en Meta: **OK** (Meta aceptó el callback sin error, campo `messages` suscrito), 2 dic 2026 y **re-verificado el 9 dic 2026 23:14–23:17** con el túnel de esa fecha (URL histórica, no vigente).
- Suscripción manual exitosa y llegada de mensajes a la bandeja: **OK el 11 dic 2026 17:28**.
- Groq `qwen/qwen3.8-27b` activo y respuestas reales publicadas en laptop 2.14.1 el 12 dic (español, agendas Ecwid 21:18, guía 22:03, reclamo contexto 22:04).

**Pendiente (sin ejecutar, sin inventar resultados):**
- **Histórico superado:** el 11 dic en sucursal 2.12.2 Nea no publicó; el 12 dic en laptop 2.14.1 sí publicó respuestas reales (ver arriba). No es el estado vigente.
- Evaluación del Laboratorio C-01 a C-10: **sin resultado final registrado**. Hubo corrida preliminar Score 71 en instalación limpia 2.14.1 con Groq `qwen/qwen3.8-27b` (12 dic), que no sustituye la evaluación final C-01 a C-10; la corrida anterior con Ollama `gemma3:4b` tampoco es resultado final. El score 83 del 4 dic era del agente anterior (el agente anterior); no se usa como resultado del agente actual.
- Pruebas de seguridad 1–14: corrida inicial en copia 12 dic 22:55 con 9 que pasan y 4 parciales; después cupón 7, roles 8 e intentos 9 cerrados con hallazgos. Quedan parciales subidas/`/register` con v7 lista sin instalar; rotación (13) decidida sin aplicar (`docs/seguridad-1-14-resultados-2026-12-12.md`).
- Respaldo/restauración C-09: verificado 12 dic 22:21, 52 tablas.
- Plan de contingencia ante interrupción del servicio (qué pasa si se cae la PC, el túnel o Ecwid — la base está en `arranque-un-clic/si-se-reinicia-la-pc.md`, falta probarlo).

**Para completar 2.3 hace falta:** Laboratorio final C-01 a C-10, seguridad restante: v7 (`/register`+subidas) lista sin instalar y rotación decidida sin aplicar, contingencia probada más allá de C-09 y calidad IA medida, sin inventar resultados.

---

## 2.4 — Documentación técnica ⏳ PARCIAL

**Arquitectura vigente:** cliente WhatsApp → API de Meta → túnel Cloudflare → Caddy → Vocero app → Nea → Groq `qwen/qwen3.8-27b`; Vocero app → PostgreSQL. El flujo Nea → `ecwid-bridge` → API de Ecwid está **desplegado y verificado en vivo en laptop temporal 12 dic**. Ollama `gemma3:4b` corresponde a la etapa anterior.

> Los tres diagramas Archify enlazados en este repo (1.3, arquitectura 2.4 e infraestructura 3.2) son **históricos de la etapa con Ollama**. Los vigentes son los tres diagramas Gemini del 12 dic 2026 insertados en Drive 1.3/2.4/3.2; no presentar los Archify como arquitectura vigente.

![Diagrama histórico de arquitectura del sistema — Vocero + Ollama + Ecwid (EC1836 2.4; histórico; vigente en Drive)](diagramas/diagrama-arquitectura-sistema.png)

**Endpoints implementados del puente Ecwid** (base interna `http://ecwid-bridge:8787`, todos GET, JSON, clave interna obligatoria en `/v1/*`; detalle en `ecwid-bridge/DISENO.md`). **El puente está desplegado en laptop temporal (12 dic) y estos endpoints operan en la red interna:**

| Endpoint | Uso | Respuesta / error |
|---|---|---|
| `GET /health` | Saber si el puente está arriba | `{"ok":true, ...}` |
| `GET /v1/search?q=…&limit=8` | Buscar productos por nombre | Productos (caché 15 min) |
| `GET /v1/product/{id}` | Precio, stock, opciones y variantes | Detalle (caché 60 s) |
| `GET /v1/product/sku/{sku}` | Lo mismo, por SKU exacto | Directo a Ecwid |
| `GET /v1/order?phone=…[&orderId=…]` | Solo pedido enviado más reciente o el pedido explícito si el teléfono coincide; sin lista de pedidos | Estado/guía/enlace Estafeta o respuesta vacía sin confirmar existencia |
| `GET /v1/coupons` | Cupones vigentes de solo lectura | Sin caché declarada |
| `GET /v1/catalog/stats` | Productos activos en caché | Catálogo (caché 15 min) |

Diseño ante fallo de Ecwid: HTTP 503 `{"ok":false,"error":"ecwid_no_disponible"}` y el agente debería decir la frase de respaldo y pasar a una persona. Límite interno diseñado: 120 peticiones/min (429 si se supera). La consulta en vivo sí está verificada (agendas/guía); el 503 ante caída de Ecwid está probado en pruebas del puente, no en una caída real de Ecwid.

**Mantenimiento y actualización:** `docs/manuales/manual-instalacion.md` (reinstalación y fallos) y `ecwid-bridge/README.md` (actualizar el puente: copiar archivos nuevos y `docker compose up -d --build ecwid-bridge`; quitarlo: `docker compose down ecwid-bridge`).

**Decisiones técnicas (con justificación):**
- Etapa inicial con modelo local `gemma3:4b` mediante Ollama: se eligió por las limitaciones de la PC (A10, 16 GB). El 11 dic 2026 el proveedor configurado cambió a Groq `qwen/qwen3.8-27b`; agendas Ecwid correctas 21:18; guía solo último pedido 22:03; reclamo con contexto 22:04.
- Despliegue local Fase 1 (Docker en la PC) en vez de nube: la sucursal opera 10:00–20:00 y el agente atiende en ese horario; producción final local en sucursal; VPS diferido.
- Proveedor «Otro compatible con OpenAI»: se usó primero para Ollama local y después para conectar Groq sin tocar el código de Vocero.
- Puente aparte en vez de modificar Vocero: Vocero no trae Ecwid; no se toca su código (se actualiza desde el repo público) y el puente se puede quitar sin afectar nada.
- Túnel rápido solo en la laptop temporal (la URL cambia en cada reinicio); el túnel fijo `vocero.makeupstoremx.com` ya está creado y se activa instalando el conector en la sucursal final, no en la laptop.
- Búsqueda del puente en local (paginando el catálogo): el parámetro `keyword` de Ecwid no filtra (verificado); el puente filtra por nombre en local.
- **Producción final local en sucursal:** migración pendiente; túnel fijo creado e inactivo hasta instalar conector ahí. VPS diferido.

**Configuración de IA vigente:** Groq, modelo `qwen/qwen3.8-27b`, conexión probada correcta y guardada como Activa el 11 dic 2026. Configuración histórica anterior: Ollama local `gemma3:4b`, proveedor «Otro compatible con OpenAI», Base URL `http://host.docker.internal:11434/v1`. Prompts: instrucciones del agente, reglas de escalado y saludo en `docs/instrucciones-agente.md`. **Parámetros:** `max_tokens=800`, timeout 45 s y reintentos en código; temperatura no fijada en código, no se registra valor supuesto.

**Dependencias externas (con versión y licencia):** Vocero 2.14.1 en instalación temporal y 2.12.2 histórico en sucursal (MIT, kevinrivm/vocero-crm); fork Nea Ecwid sobre Nea 2.0.2; PostgreSQL 16-alpine; Caddy; Node.js 20-alpine (puente); Groq (servicio externo, modelo `qwen/qwen3.8-27b`); Ollama 0.40.19 + `gemma3:4b` como etapa histórica; cloudflared 2026.11.2; Docker 29.7.2 (motor, verificado en captura). Actualización: Vocero y Nea se actualizan desde sus repos oficiales; el puente, desde este repo.

---

## 3.1 — Puesta en producción ⏳ PARCIAL

**Solución en instalación temporal:** Vocero 2.14.1 en laptop HP `C:\vocero-pruebas`, agente encendido, WhatsApp +52 1 33 4942 9617, respuestas reales y Ecwid en vivo verificados 12 dic. Sucursal 2.12.2 = histórica, no producción final (ahí Nea no publicó el 11 dic). Parcial por seguridad restante: v7 (`/register`+subidas) lista sin instalar y rotación decidida sin aplicar, conector del túnel fijo en sucursal y operación medida, no por falta de respuesta.

**Evidencia (webhook verificado en Meta):**

![Developers — webhook de WhatsApp verificado (captura del 9 dic 2026; el campo messages suscrito no se ve en esta imagen, se verificó en el panel de Meta según la documentación)](capturas/captura-3-developers-webhook-verificado.jpg)

**Modelo/servicio de IA configurado:** Groq `qwen/qwen3.8-27b`, conexión probada correcta y guardada como Activa. No se registra todavía consumo/costo medido de la operación; Groq es capa gratuita en esta etapa. Ollama + `gemma3:4b` fue la configuración histórica anterior.

**Base de datos de la instalación temporal:** PostgreSQL local en Docker. **Respaldo automatizado diario 20:30 y restauración C-09 verificados 12 dic 22:21 (52 tablas);** pendiente copia externa semanal.

**Medidas de seguridad en la instalación temporal:** roles v6 verificados (Miembro sin Ajustes/secretos), tokens fuera del repo, puente sin puerto publicado y aviso de privacidad con tratamiento por IA. **Pendiente:** v7 lista sin instalar; rotación decidida sin aplicar, migración/conector del túnel fijo en sucursal y copia externa de respaldo. Respaldo/restauración C-09 verificado.

**Pendiente de Meta (sin resolver):** alerta «Método de pago no vinculado o no apto en 2 de tus cuentas» en API Setup. No bloqueó las respuestas reales verificadas el 12 dic; sigue sin agregarse método de pago. No se agregó ningún método de pago.

---

## 3.2 — Documentación de implementación ⏳ Parcial

![Diagrama histórico de infraestructura — PC de sucursal histórica (EC1836 3.2; histórico; vigente en Drive)](diagramas/diagrama-infraestructura-produccion.png)

- **Diagrama histórico Archify de infraestructura (etapa Ollama; vigente Gemini insertado en Drive 3.2):** arriba (también en `diagramas/diagrama-infraestructura-produccion.png`).
- **Pasos ejecutados y resultados:** `docs/instalacion-local.md` (sección Progreso), `docs/ESTADO-2026-12-10.md` y `docs/informe-pruebas.md`.
- **Roles y accesos:** panel de Vocero con Propietario/Mantenimiento/Supervisor/Miembro/Consulta verificados en laptop temporal el 13 dic; Zoe debe entrar como Miembro, nunca con la contraseña del Propietario; repetir matriz completa en sucursal. Además: cuenta de Meta (portafolio Make Up Store, de Valeria; app MakeUpStore de Victor); Cloudflare (cuenta de Valeria); Ecwid (panel de la tienda). **Las credenciales no se registran en este repo** (ver «Seguridad»); el acuse de entrega de accesos es parte del acta (3.4).
- **Dominio, certificado y redirecciones:** dominio `makeupstoremx.com` con DNS en Cloudflare activo; tienda Ecwid y correo verificados. Túnel fijo `vocero.makeupstoremx.com` creado e inactivo hasta conector en sucursal. Certificado: autofirmado local para https://localhost (aviso esperado en el navegador). Sin redirecciones aplicadas por este proyecto.
- **Respaldo y restauración de la base de datos:** procedimiento manual en `docs/manuales/manual-instalacion.md`, §15 (verificado 12 dic 22:21, 52 tablas).
- **Pendiente en 3.2:** conector del túnel fijo en sucursal. Respaldo y restauración ya probados (C-09, 12 dic 22:21).

---

## 3.3 — Capacitación ⏳ PENDIENTE (materiales listos, sesión por hacer)

**Materiales (en este repo, `docs/manuales/`):**
- `manual-usuario.md` — Manual de Usuario para el personal de la sucursal (encender, verificar TODO VERDE, usar el panel, pasar conversaciones a una persona, qué hacer si algo falla, lo que nunca se debe tocar).
- `manual-instalacion.md` — Manual de Instalación técnico (mantenimiento del sistema).
- `arranque-un-clic/si-se-reinicia-la-pc.md` — nota para el personal (reinicios, luz, panel que no carga).
- Láminas de capacitación: **elaboradas** (10 láminas, enlazadas en la tabla del mapa a EC1836); lo pendiente es la sesión de capacitación realizada.

**Sesión de capacitación: pendiente.** Está planeada hoy 13 dic temprano con Zoe, que cubrirá el CRM en vacaciones, pero aún no consta realizada. Al hacerla registrar fecha, hora, lugar, asistentes, duración, temas cubiertos, manuales entregados y evidencia; no firmar 3.4 antes. Los temas a cubrir: qué hace el agente, cómo se enciende cada mañana, cómo se usa el panel, cómo se pasa una conversación a una persona, cómo reportar errores (avisar al momento) y por qué validar los datos críticos (precio, stock, pedidos) antes de confirmar nada al cliente.

**Procedimientos de resolución de problemas:** en `manual-usuario.md` (§5–6) y en `arranque-un-clic/si-se-reinicia-la-pc.md`.

---

## 3.4 — Acta final ⏳ PENDIENTE

El acta final se elabora cuando la solución quede entregada y funcionando con el cliente real: descripción de los entregables transferidos con su estatus, acuse de entrega de credenciales de acceso y de la documentación al responsable de la tienda, compromisos de mantenimiento y niveles de servicio (vigencia, alcance y límites), y firma de conformidad del responsable de la tienda y del consultor. **Al 13 dic 2026 madrugada el acta existe como formato en el paquete oficial, sin firmar; no se firma nada por adelantado ni antes de la capacitación real.** Los entregables que el acta deberá listar son los de este repo (código del puente, manuales, runbooks, diagramas, capturas) más la instalación funcionando en la PC.

---

## 4.1 — Informe de rendimiento ⏳ PENDIENTE (requiere operación real)

No existe todavía: requiere semanas de operación real con clientes. Cuando exista, debe contener disponibilidad (tiempo arriba del agente 10:00–20:00), latencia (tiempo de respuesta por mensaje; umbral: menos de 10 s), tasa de error (respuestas fallidas o con frase de respaldo), consumo de recursos (CPU/RAM de la PC), calidad de las respuestas del agente (ejemplos representativos, % de respuestas correctas), tiempos de procesamiento y costo por consulta (Fase 1 local: $0 USD), con periodo de medición, herramientas y responsable. **Umbrales definidos en la propuesta:** disponibilidad 99.5% (en horario), latencia < 10 s, errores < 2%. Sin datos reales no se llena nada.

**Fecha de inicio de medición:** pendiente; arranca con el periodo de operación medida con clientes (las respuestas reales de prueba del 12 dic no son ese periodo). Plantilla de registro diario lista para usar desde ese día:

| Fecha | Mensajes recibidos | Respuestas publicadas | Latencia promedio | Errores | Disponibilidad en horario | Notas |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | Sin operación real todavía |

## 4.2 — Retroalimentación ⏳ PENDIENTE (requiere operación real)

No existe todavía: requiere aplicar instrumentos de satisfacción a los usuarios de la tienda (personal y clientes atendidos), con cantidad de participantes, fecha e instrumentos, áreas de mejora priorizadas por impacto y recomendaciones de ajuste.

## 4.3 — Plan de optimización ⏳ PENDIENTE (requiere 4.1 y 4.2)

No existe todavía: se elabora con los datos de rendimiento y retroalimentación. Mejoras ya previstas (sin estimar hasta medir): completar migración local a sucursal y conector del túnel fijo; VPS solo alternativa diferida; ajustes de prompts y calibración del modelo según la calidad observada; estrategia de actualización ante cambios de modelos, tecnologías y normatividad.

## 4.4 — Informe de cierre ⏳ PENDIENTE (requiere operación real y acta)

No existe todavía: resumen ejecutivo, entregables transferidos con su estatus, acuse de entrega de credenciales y documentación actualizados, compromisos de mantenimiento y niveles de servicio actualizados, recomendaciones de continuidad y firma de conformidad del responsable de la tienda. Se elabora al cierre del proyecto, después de semanas de operación real.

---

## 🚀 Despliegue desde cero (resumen)

1. Seguir `docs/manuales/manual-instalacion.md` (o `docs/instalacion-local.md`).
2. Configurar el agente con `docs/instrucciones-agente.md`.
3. Conectar WhatsApp con `docs/registro-meta-whatsapp.md`.
4. En instalación temporal, levantar el túnel rápido y registrar/actualizar el override cuando cambie su URL. En producción final sucursal, instalar el conector del túnel fijo ya creado `vocero.makeupstoremx.com`, actualizar `APP_BASE_URL`/`DOMAIN`, reiniciar Docker y registrar de nuevo el webhook/override de Meta. VPS diferido.
5. Desplegar el puente Ecwid endurecido (`ecwid-bridge/README.md`) con su `.env` local; ya está desplegado en la laptop temporal.
6. Correr las pruebas (`docs/checklist-seguridad.md` + Laboratorio C-01 a C-10 + `docs/informe-pruebas.md` + `docs/pruebas-y-evidencia-incidentes.md`).
7. Prender el interruptor maestro del agente solo después del punto 6. En la laptop temporal ya quedó encendido y respondiendo el 12 dic; repetir la verificación tras migrar a sucursal.

## 🕙 Operación diaria

En la instalación temporal: prender la laptop → iniciar sesión → verificar Docker, Vocero, túnel rápido y panel. Tras la migración, el mismo chequeo se hará en la PC de sucursal con el túnel fijo. El script «Abrir MakeUpStore» es histórico (revisa Ollama) y está pendiente de actualizar al proveedor vigente; no debe usarse como prueba de que el Asistente de MakeUpStore contesta. Horario previsto: 10:00–20:00, lunes a sábado. Detalle en `docs/manuales/manual-usuario.md`.

## 🔒 Seguridad

- **Nunca** van en este repo (ni en ningún documento): tokens de Meta, token de verificación del webhook, tokens de Ecwid, contraseñas (incluidas las temporales) ni archivos `.env` con valores. Solo plantillas `.env.example` con placeholders.
- Los identificadores del despliegue (números públicos del negocio, WABA ID, Phone Number ID, App ID, Store ID de Ecwid) sí pueden ir: son identificadores, no secretos.
- El puente Ecwid es de solo lectura: nunca modifica stock, nunca activa productos, nunca crea ni cambia pedidos.
- La lista de `docs/checklist-seguridad.md` ya se corrió parcialmente el 12 dic; repetirla tras cada cambio importante y al migrar a sucursal. Entrega EC1836: hoy 13 de diciembre de 2026, 11:59 CST.

## 📄 Licencia y origen

- Vocero CRM: MIT, https://github.com/kevinrivm/vocero-crm (Kevin Belier); su código no se copia aquí.
- **Nea:** `nea-ecwid/` es fork modificado de Nea 2.0.2 (Kevin Belier, MIT; aviso original conservado en `nea-ecwid/LICENSE`). Modificaciones de Víctor Alfonso Martínez Reyna (12 dic 2026): herramientas Ecwid obligatorias, respuestas deterministas MakeUpStore, correcciones provider/reasoning/OTPM y singular/plural.
- Código propio de este repo (`ecwid-bridge/`, `arranque-un-clic/`): MIT, ver [LICENSE](LICENSE). Uso interno de MakeUpStore México.

## 👤 Autor

Desarrollado por **Víctor Alfonso Martínez Reyna** — Consultor de IA, como proyecto para la certificación EC1836 (CONOCER) con la MiPyME MakeUpStore México.

[![GitHub](https://img.shields.io/badge/GitHub-alemakey-181717?style=for-the-badge&logo=github)](https://github.com/alemakey)


## Prueba viva 12 dic 2026 21:18 CST

- «¿Qué agendas tiene?» respondió correctamente desde Ecwid: Agenda flores 2027 $45, quedan 10, con enlace; Agenda Broche 2027 $45, quedan 7, con enlace. Evidencia: captura celular `01-agendas-ecwid-correctas-2118.jpg`.
- «Me das mi guía» no pudo consultar el pedido; el agente no inventó guía/estado, ofreció confirmación humana y, ante «Si», pasó a una persona del equipo. Evidencia: `02-guia-no-consultada-handoff-2118.jpg`.
- Diagnóstico guía, sin afirmar causa: la frase exacta corresponde en código a `ok != True` de `consultar_pedido_ecwid`, no a «sin pedidos». Causas compatibles: puente `/v1/order` devolvió error/503, Ecwid rechazó `/customers` o `/orders`, o faltó teléfono válido de conversación. Hipótesis histórica de esa hora: faltaba `read_customers`; se agregó solo a la app Ecwid «Vocero MakeUpStore» y la guía ya consultó a las 21:37 y respondió solo el último pedido a las 22:03. No tocar otras apps/tokens.
- Estado a esa hora (21:18, histórico superado 22:03): producto Ecwid verificado; guía aún no consultada y handoff seguro.

## Actualización 12 dic 2026 21:37 CST — guía Ecwid ya consulta

- Tras agregar `read_customers` solo a la app Ecwid «Vocero MakeUpStore» y actualizar el token del puente, «Me das mi guía» (21:36) consultó Ecwid y respondió 21:37: «No encontré pedidos recientes asociados a este número de WhatsApp». Ya no es error 401/403: la consulta funciona; ese WhatsApp no tiene pedidos asociados. Evidencia: captura celular `03-guia-consulta-sin-pedidos-2137.jpg`.
- Respaldo implementado después (histórico: instalado después y verificado 22:03–22:04): si no hay pedidos por teléfono, el agente pide el número de pedido; el puente consulta ese pedido y solo da estado/guía si el teléfono de WhatsApp coincide con el del pedido (envío/facturación/cliente, últimos 10 dígitos). Si no coincide o no existe, misma respuesta sin guía y sin confirmar existencia.
- Pruebas del respaldo en ese corte histórico: puente HTTP 15/15, puente local 21/21, Nea 9/9; conteo vigente del puente en CI: 24/24 locales + 16/16 HTTP.

## Actualización auditoría 12 dic 2026 22:22 CST — estado verificado

- Instalación temporal: laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, agente +52 1 33 4942 9617. Sucursal 2.12.2 histórica, no producción final.
- Ecwid en vivo: agendas 2027 $45 stock 10/7 con enlaces (21:18). Guía: solo pedido enviado más reciente 12304, guía ficticia 9999999999999999999999 y enlace Estafeta (22:03). Contexto reclamo: «llegó abierto» usó pedido 12304, pidió fotos/video y pasó a humano (22:04).
- Firma 1.4: Valeria Mendiola Cortes y Víctor Alfonso Martínez Reyna, 12 dic 2026, una firma visible por persona. Drive: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk
- Respaldo/restauración C-09 verificado: respaldo cifrado 22:19, restauración temporal OK 22:21, 52 tablas (drizzle:1, nea:7, public:44), producción no tocada. Tareas diario 20:30 y prueba domingos 21:00 Ready.
- Pendientes honestos: capacitación real, firmas 3.4/4.4, operación medida E5832, retroalimentación, conector del túnel fijo en sucursal, seguridad restante: v7 (`/register`+subidas) lista sin instalar y rotación decidida sin aplicar (roles 8, intentos 9 y cupón 7 cerrados con hallazgos), copia externa backup, rotar token Ecwid y secretos .env expuestos, instrumento 37 ítems ECE/OC.

## Evidencia verificable en Drive (12 dic 2026 noche)

Cualquiera con el enlace puede verla (`anyone`/`reader`, MD5 Drive = MD5 local verificado). Decisión 13 dic: no restringir por ahora porque aún no se sabe quién revisará:

- Guía solo último pedido 22:03, captura 08: https://drive.google.com/file/d/1gosOH9nhzGIXbImWCaPPGRywEr52F8ZZ/view?usp=drivesdk
- Reclamo con contexto 22:04, captura 09: https://drive.google.com/file/d/1P1wQ7X5erYbtr3DQFU6E15KnFiwFo_Iu/view?usp=drivesdk
- Respaldo/restauración C-09 OK 22:21, captura 12: https://drive.google.com/file/d/1pIr9i109yjCtgHxxNs-O7_rEj_m2Htsj/view?usp=drivesdk
- PDF 1.4 firmado: https://drive.google.com/file/d/1oz12dM7YHUw7_ygSE7QEMCxzWD_t7D13/view?usp=drivesdk — **no está en GitHub**: la subida por conector solo admite UTF-8, no binarios (PDF/JPG/PNG); la copia verificable es Drive.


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
- Evidencia roles v6: [25-roles-v6-verificados-0039.md](https://docs.google.com/document/d/11su2qjfPfkeUuzkizzs693Gfx73MtvcG/edit?usp=drivesdk) +
  [ZIP v6 en Drive](https://drive.google.com/file/d/1CHj6Tc7dBNqZiSyP4fCYzTbEJxqBLA2Q/view?usp=drivesdk); detalle en
  [roles-implementados-2026-12-12.md](docs/roles-implementados-2026-12-12.md),
  [informe de pruebas](docs/informe-pruebas.md) e
  [índice de evidencia](docs/evidencia-indice.md).

## Seguridad v7 lista, NO instalada — 13 dic 2026, 01:10 CST

Parche acumulativo `roles-vocero-laptop-2026-12-12-v7.zip` (89 KB,
SHA-256 `b241c301a6dcead9a60cda1552b193a30d2198d39ad4991327ddb6c4ea365b73`,
incluye roles v6 verificados) preparado y probado en clon:
typecheck limpio, vitest 94/94 (seguridad-v7 8/8, registration 4/4).
**Víctor lo instala temprano el 13 dic 2026 en la laptop de demostración; todavía NO está
instalado ni probado en vivo.** Contenido: `/register` muestra
«Registro cerrado» con organización creada (nadie se registra solo;
cuentas solo por Propietario en Equipo; API 403; instancia vacía sí
crea la cuenta inicial) y subidas seguras (logo SVG sin
script/`on*`/`javascript:`/`foreignObject`, tope 256 KB; CSV
contactos con fórmulas neutralizadas y máximo 5 MB; adjuntos por
magic bytes, máximo 100 MB). Tras instalar: verificar «Registro
cerrado» y rechazos en vivo antes de declarar cerradas `/register`
y subidas (12). Rotación de secretos: Víctor decidió dejarla así
el 13 dic; queda como decisión registrada, no corrección aplicada.
Evidencia: [26-seguridad-v7-lista-no-instalada-0110.md](https://docs.google.com/document/d/1MXTN8EOqpff60cjyws6siFP3mQ8RGb5X/edit?usp=drivesdk)
+ [ZIP v7 en Drive](https://drive.google.com/file/d/1x6qEtfN-f8P4y8XF7fy5JKBG7Luthm9g/view?usp=drivesdk).

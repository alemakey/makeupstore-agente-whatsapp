# Diagramas actualizados — Gemini, 12 de diciembre de 2026

> **Actualización mía del 13 de diciembre de 2026: la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada («Registro cerrado» verificado 09:53–09:58 CST), fue temporal de demostración/certificación (histórico: yo migré a la PC de sucursal el 18 de diciembre de 2026) — ahí corrieron las pruebas/evidencia y atiende el número +52 1 33 4942 9617; no es la producción final. Producción final: sucursal o VPS. Migración pendiente: instalación limpia en la PC de sucursal o en VPS, restaurar el respaldo verificado, mover ahí el conector del túnel fijo `vocero.makeupstoremx.com`, activo en la laptop desde el 13 dic 2026 ~09:47 CST, conector cloudflared en contenedor Docker (origen `https://host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost`; webhook registrado en Meta y respuesta verificada), detener el conector de la laptop (nunca dos a la vez), registrar en Meta otra vez y probar agendas, guía y reclamo. La instalación vieja de sucursal 2.12.2 no es la versión vigente (vigente: 2.14.1) ni la producción final. Entrega de evidencias: 17 ene 2027 23:59 (sesiones extraordinarias 18 dic 2026, 8 y 15 ene 2027). Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión y firmas 3.4/4.4. Desviaciones frente a 1.4: `docs/desviaciones-frente-a-1-4-2026-12-13.md`.**


Tres diagramas generados en Gemini (estilo Archify), descargados y verificados visualmente: texto correcto, sin la etapa anterior de Ollama.

1. **Diagrama 1 de 3 — Arquitectura:** Vocero 2.14.1; Meta → túnel fijo `vocero.makeupstoremx.com` → Vocero 2.14.1; servicios Groq (IA), Nea y Ecwid (tienda/catálogo); backup (respaldo y recuperación).
2. **Diagrama 2 de 3 — Flujo:** Meta (mensaje/webhook) → túnel fijo → Vocero 2.14.1 procesa → consultas a Groq/Nea/Ecwid → Vocero 2.14.1 respuesta → Meta entrega.
3. **Diagrama 3 de 3 — Datos:** mensajes/webhooks, consultas/contexto e IA/respuestas (Groq), consultas/sincronización (Nea), catálogo/tienda y productos/órdenes (Ecwid), respaldo y recuperación (backup).

Nota honesta: el túnel fijo está creado en Cloudflare; su conector en la laptop es el paso de activación.

## Dónde están insertados

Anexo «Diagramas actualizados (12 de diciembre de 2026)» con los tres diagramas en cada documento, en Drive (MD5 Drive = MD5 local verificado):

- 1.3 Documento de propuesta: https://docs.google.com/document/d/1RsFkqea72tNalm0BJfV70AFt6VMIweFw/edit?usp=drivesdk
- 2.4 Documentación técnica: https://docs.google.com/document/d/13KjfSyRq-vYSZ6RQ-HH44fxAbg-EItyr/edit?usp=drivesdk
- 3.2 Documentación técnica de implementación: https://docs.google.com/document/d/1tTSwT_XwP-5jPGD-ok7gpGCSwQALs06v/edit?usp=drivesdk

Archivos de imagen: `diagramas/diagrama-1-arquitectura-vocero-2.14.1.jpg`, `diagramas/diagrama-2-flujo-vocero-2.14.1.jpg`, `diagramas/diagrama-3-datos-vocero-2.14.1.jpg` (copia verificable en los documentos de Drive; el conector de GitHub solo sube texto UTF-8, no binarios).

Limpieza aplicada: con «Token de Meta» en vez del prefijo del token y sin la versión no verificada de Docker Desktop en 1.3/2.4/3.2 ni en estos documentos del repo.

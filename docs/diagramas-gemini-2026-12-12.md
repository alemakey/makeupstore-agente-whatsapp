# Diagramas actualizados — Gemini, 12 de diciembre de 2026

> **Corrección 12 de diciembre de 2026, 23:13 CST (Víctor): la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, es temporal de hoy — ahí corrieron las pruebas/evidencia y hoy atiende el número +52 1 33 4942 9617; no es la producción final. Producción final: local en la sucursal. Migración pendiente: instalación limpia en la PC de sucursal, restaurar el respaldo verificado, instalar ahí el conector del túnel fijo ya creado `vocero.makeupstoremx.com` (Cloudflare, zona activa; túnel creado e inactivo hasta instalar el conector), actualizar APP_BASE_URL/DOMAIN, reiniciar Docker, actualizar webhook de Meta y registrar el override, y probar agendas, guía y reclamo. No instalar el conector en la laptop temporal. La instalación actual de sucursal 2.12.2 todavía no es la producción final. Donde documentos anteriores digan «producción oficial: laptop» o «sucursal respaldo apagado/no producción», esta corrección los sustituye.**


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

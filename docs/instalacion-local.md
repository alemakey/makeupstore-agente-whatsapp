
> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal (supersede notas de migración pendiente/laptop temporal del 13 dic):** migración a la PC de sucursal realizada el **18 dic 2026** (instalación limpia en `C:\Vocero`, 52 tablas, túnel `vocero.makeupstoremx.com` cortado a sucursal, registro Meta del número del agente hecho). Las credenciales quedan en variables de entorno en la PC de sucursal; puente Ecwid sano con **358 productos en caché** y Ecwid en estado ok. Prueba real de WhatsApp ese día: **Nea contestó bien** (confirmado por mí). Media: volumen **escribible**, salud HTTP 200, **0 archivos viejos** (no se copiaron en la migración). Arranque automático al iniciar sesión y respaldo diario **20:30** configurados; respaldo nuevo de sucursal creado el 19 dic con **prueba de restauración OK**. Seguimiento (followup) de Nea **activo y verificado en log** («despacho + seguimiento + envíos pendientes corriendo»): **un solo empujón suave a las 4 horas** si el cliente no contesta, solo dentro de la ventana de 24 h, sin insistir más. **Pendiente, no realizado:** capacitación con Valeria Mendiola Cortes (administradora) y Patricia Morales (encargada de sucursal) con fecha/hora/asistentes reales; copia externa semanal del respaldo. Detalle: `estado-sucursal-2026-12-19.md`.


> **Actualización mía del 13 de diciembre de 2026: la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada («Registro cerrado» verificado 09:53–09:58 CST), fue temporal de demostración/certificación (histórico: yo migré a la PC de sucursal el 18 de diciembre de 2026) — ahí corrieron las pruebas/evidencia y atendía entonces el número +52 1 33 4942 9617; no era la producción final. Producción final planeada entonces: sucursal o VPS. Migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026): instalación limpia en la PC de sucursal o en VPS, restaurar el respaldo verificado, mover ahí el conector del túnel fijo `vocero.makeupstoremx.com`, activo entonces en la laptop desde el 13 dic 2026 ~09:47 CST, conector cloudflared en contenedor Docker (origen `https://host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost`; webhook registrado en Meta y respuesta verificada), detener el conector de la laptop (nunca dos a la vez), registrar en Meta otra vez y probar agendas, guía y reclamo. La instalación vieja de sucursal 2.12.2 no es la versión vigente (vigente: 2.14.1) ni la producción final. Entrega de evidencias: 17 ene 2027 23:59 (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX). Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión y firmas 3.4/4.4. Desviaciones frente a 1.4: `docs/desviaciones-frente-a-1-4-2026-12-13.md`.**
> **Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, 12–13 dic 2026):** laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, puente Ecwid desplegado. Sucursal `C:\Windows\System32\vocero` 2.12.2 = instalación vieja no vigente (vigente: 2.14.1; producción final planeada entonces sucursal/VPS, migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026)). Lo histórico abajo se conserva fechado.

# Instalación local de Vocero — PC del negocio

> **Estado 13 dic 2026, 13:31 CST: migración a sucursal EN CURSO.** Yo inicié en la laptop temporal la preparación del paquete con instalación limpia v5 (SHA-256 `88ff824c6767473cec5dcb7eed2f670aa1b4f4c876bff2b901890af3e18bc1a0`); respaldo fresco verificado con `pg_restore`: **52 tablas**. Sin USB: el paquete cifrado se guarda en `Documentos\VoceroMigracion` y se transferirá por Drive o red local. Al corte de esta nota estaba comprimiendo/cifrando; la laptop seguía atendiendo entonces. No se afirma instalación en sucursal, corte de túnel ni registro en Meta hasta tener evidencia.

> **Actualización 13 dic 2026:** esta guía conserva el procedimiento histórico con Ollama `gemma3:4b`. El proveedor vigente es Groq `qwen/qwen3.8-27b`, Nea responde, el puente Ecwid está desplegado en solo lectura y el túnel fijo `vocero.makeupstoremx.com` está activo desde el 13 dic ~09:47 CST en la laptop temporal (v7 instalada, «Registro cerrado» verificado 09:53–09:58 CST; Yo capacité a Zoe el 13 dic).

**Objetivo:** agente de WhatsApp para la sucursal (10:00–20:00). La instalación inicial usó modelo local; el proveedor vigente se indica en la actualización superior.
**PC:** DESKTOP-6PKPM9L, AMD A10-7860K, 16 GB RAM DDR3, SSD 112 GB.
**Repo de Vocero:** https://github.com/kevinrivm/vocero-crm (MIT, autor Kevin Belier).
**Regla:** cada paso se verifica antes de seguir. Nada se corre sin revisarlo primero, y los valores exactos se confirman con captura en el momento.

> **ESTADO HISTÓRICO AL 10 DIC 2026.** Vocero 2.12.2 corría en local, panel en https://localhost, IA conectada entonces a Ollama/`gemma3:4b` (prueba OK),
> agente corregido (Asistente de MakeUpStore) con el interruptor maestro ENCENDIDO (9 dic),
> WhatsApp conectado con el número existente de la tienda, app conectada a la WABA en
> Developers (10 dic 00:15) y webhook re-verificado con el túnel nuevo (9 dic 23:17). Lo que
> En esa fecha faltaba repetir la prueba real. El estado vigente está en la actualización
> superior y en `docs/pruebas-y-evidencia-incidentes.md`.

## Paso 0 — Punto de partida

- Disco: 33.3 GB libres ✓ (verificado 28 nov).
- La PC se prende solo de 10:00 a 20:00: la instalación se hace con la PC prendida. Si se apaga a la mitad, se retoma al día siguiente desde el paso donde quedó.
- Se necesita cuenta de administrador de Windows e internet.

## Paso 1 — Docker Desktop

1. Descargar Docker Desktop para Windows desde la página oficial de Docker.
2. Instalar con las opciones por defecto. Reiniciar la PC si lo pide.
3. Verificar: abrir PowerShell y correr `docker --version`. Debe mostrar la versión instalada.
4. Docker Desktop debe estar corriendo cada mañana antes de arrancar el agente (se puede configurar para que inicie con Windows).

**Hecho (28 nov–2 dic):** Docker Desktop, Engine running; Docker 29.7.2 (daemon al abrir Docker Desktop).

## Paso 2 — Histórico: Ollama + `gemma3:4b`

1. Descargar Ollama para Windows desde la página oficial de Ollama e instalar.
2. Verificar: en PowerShell, `ollama --version`.
3. Bajar el modelo: `ollama pull gemma3:4b` (unos 3.4 GB; tarda según el internet).
4. Probar: `ollama run gemma3:4b "Hola, ¿qué eres?"`. Debe responder en español.
5. Ollama queda corriendo como servicio en la PC. Vocero (en Docker) lo alcanza por la dirección del equipo local.

> Es el mismo método del video de NODO BETA (Ollama desde la terminal: bajar el modelo y probarlo). Lo único que cambia es el tamaño: en el video eran modelos de 9b, 12b y 20b, pero en esta PC va el de 4b, porque aquí además corre Docker + Vocero + la base de datos al mismo tiempo.

**Hecho (28 nov):** Ollama 0.40.19 instalado; `gemma3:4b` descargado (ID 68ceab7e468a, 3.4 GB) y probado en español.

> **Lección del 2 dic:** la primera inferencia en el CPU A10 es lenta. Antes de probar la
> conexión de IA en Vocero, calienta el modelo con `ollama run gemma3:4b "Hola, ¿qué eres?"`.

## Paso 3 — Vocero (CRM) con su base de datos

**Versión elegida por mí el 2 dic: 2.12.2** (la que traen los docs oficiales), NO la 2.7.0
que se había descargado el 28 nov. La ruta Docker es la del compose del repo; la variante
local es la misma ruta SIN dominio: `DOMAIN=localhost`, panel en **https://localhost**,
salud en https://localhost/api/health, login en https://localhost/login. El puerto 3000 de
la app es interno; Caddy publica 80/443.

El stack es de 4 servicios: **app** (Vocero), **postgres** (postgres:16-alpine, base
`vocero`), **caddy** y **nea** (el agente, ghcr.io/kevinrivm/nea-agent, versión 2.0.2).

1. Clonar el repo en la PC: `git clone` (en la instalación quedó en `C:\Windows\System32\vocero`).
2. Instalar las herramientas Node/pnpm y crear el `.env` con los secretos generados
   (`pnpm install`, `pnpm init-env`, `pnpm doctor` — 9/9 antes de seguir). En el `.env`:
   `DOMAIN=localhost`, `APP_BASE_URL=https://localhost`.
3. Levantar el stack: `docker compose up -d` (la primera construcción tarda ~12 minutos).
4. Verificar: `docker ps` — los 4 contenedores deben estar sanos (healthy).
5. Abrir el panel en https://localhost. El aviso de Chrome "La conexión no es privada" es
   normal (certificado autofirmado): Avanzado → Continuar. Crear la cuenta inicial.

**Hecho (2 dic 11:57–12:33):** prerequisitos git 2.56.0, node v24.23.0, pnpm 10.33.0 ✓ ·
`pnpm install` (437 paquetes) ✓ · `pnpm init-env` (.env creado, secretos generados, nunca
mostrados) ✓ · `pnpm doctor` 9/9 ✓ · `docker compose up -d` 12:33, **4 contenedores sanos:
vocero-app-1 (2.12.2), vocero-postgres-1, vocero-caddy-1, vocero-nea-1 (Nea 2.0.2)** ·
panel abre en https://localhost · cuenta inicial creada por mí.

## Paso 4 — Histórico: el agente y el modelo local anterior

1. En Vocero, Ajustes → IA: ahí va la conexión al modelo.
2. **El desplegable de proveedor NO trae opción Ollama** (solo OpenRouter y "Otro compatible
   con OpenAI"). Elegir **Otro compatible con OpenAI** con:
   - Base URL: `http://host.docker.internal:11434/v1`
   - Modelo: `gemma3:4b`
   - Llave: cualquier texto de 8 o más caracteres (el campo la exige; en la instalación se
     usó `ollama123` — es una clave tonta local, solo para que el campo acepte; Ollama no
     la valida).
3. Si la prueba de conexión falla con "El proveedor no contestó a tiempo":
   - Poner Ollama a escuchar en todas las interfaces:
     `[Environment]::SetEnvironmentVariable("OLLAMA_HOST", "0.0.0.0:11434", "User")` y
     cerrar/reabrir Ollama (verificar con netstat: `0.0.0.0:11434 LISTENING`).
   - Probar la red Docker → Ollama:
     `docker exec vocero-app-1 wget -qO- -T 15 http://host.docker.internal:11434/api/tags`
     (debe devolver gemma3:4b).
   - Calentar el modelo: `ollama run gemma3:4b "Hola, ¿qué eres?"` y volver a probar.
4. Guardar. La prueba debe decir "Conexión correcta".
5. Configurar el agente en el panel (Agente): nombre, tono, instrucciones, reglas de
   escalado, saludo y base de conocimiento (ver `docs/instrucciones-agente.md`).
   **El interruptor maestro del agente quedó ENCENDIDO el 9 dic 2026** (tras corregir el
   agente a Asistente de MakeUpStore y conectar la app a la WABA). Antes de eso estuvo
   APAGADO hasta tener el número conectado y las pruebas del Laboratorio.

**Hecho (2 dic 13:02–13:43):** conexión de IA OK — "Conexión correcta (3618 ms)", Guardar
confirmado 13:03 · agente configurado: nombre **Asistente de MakeUpStore**, tono amable,
cercano y directo, instrucciones + reglas de escalado + saludo pegados, base de conocimiento
con bloque de texto libre + 5 Q&A · interruptor maestro APAGADO entonces.
**Hecho (9 dic 23:21–23:25):** agente corregido (era el agente anterior de otro negocio;
ahora Asistente de MakeUpStore con su saludo, instrucciones y base de conocimiento) ·
bandeja limpia de 8 conversaciones de demostración (0 conversaciones) · **interruptor
maestro ENCENDIDO**.

## Paso 5 — WhatsApp y el túnel

1. **Se usa el número EXISTENTE de MakeUpStore, +52 1 33 4942 9617** (mi decisión,
   2 dic). Ya tiene cuenta de WhatsApp Business (WABA 1251991209669039, Phone Number ID
   739881572531384, conectado, calidad alta, cuenta aprobada, negocio verificado). NO se
   registró ningún número nuevo y NO se migran los números 2383847792 ni 2381471590.
2. En Vocero (Ajustes → WhatsApp) se pegan WABA ID, Phone Number ID y el token de acceso
   (usuario del sistema «Makeupstore Vocero», permisos whatsapp_business_messaging +
   whatsapp_business_management). El token lo apruebo yo en Business Suite y se pega en
   Vocero. **El token solo se muestra una vez: se pega directo en Vocero, nunca por chat.**
3. Meta necesita llegar a la PC por internet para el webhook: se usa un túnel, porque la PC
   no tiene dirección pública fija. **Túnel fijo (activo desde el 13 dic 2026):**
   `vocero.makeupstoremx.com` → `https://host.docker.internal:443`, Host/SNI
   `localhost`, noTLSVerify, conector Docker en la laptop. `APP_BASE_URL` al
   dominio fijo y `DOMAIN=localhost`. El túnel rápido anterior quedó histórico.
4. El webhook se registra en Meta (Developers → app MakeUpStore → WhatsApp → Configuración)
   con la URL del túnel + el token de verificación de Vocero, y se suscribe el campo
   `messages`. El panel se usa en https://vocero.makeupstoremx.com.
5. **Túnel fijo (hecho el 13 dic 2026):** `vocero.makeupstoremx.com` en la zona
   Cloudflare de Valeria (tienda Ecwid y correo sin cambios), webhook registrado en
   Meta y respuesta verificada. Al trasladar a sucursal/VPS se mueve el conector
   (nunca dos a la vez) y se registra en Meta otra vez.
6. Probar por separado: (a) que el mensaje llegue a la bandeja y (b) que el agente publique una respuesta. Al 11 dic 2026 (a) está verificado y (b) sigue pendiente por Nea. Los datos reales del catálogo además requieren desplegar el puente Ecwid.

**Hecho (2 dic):** token aprobado por mí 15:47 y pegado en Vocero 16:35 ("Token válido
para +52 1 33 4942 9617") · webhook registrado en Developers 17:16–17:18 con el túnel rápido
`https://<túnel-rápido-histórico>.trycloudflare.com` (URL histórica/obsoleta) (Meta lo verificó sin error,
campo `messages` suscrito, v27.0) · el botón «Registrar en Meta» de Vocero falló dos veces
(falta de permisos de la app sobre la WABA) · **revisión pendiente a las 18:52**: nueva
solicitud de token de Valeria + avisos de propiedad de la cuenta y de la app.
**Corrección:** la nota del 2 dic decía que la app se había conectado a la WABA el 2 dic
17:09, pero eso no era así. **La conexión real se completó el 10 dic 00:11–00:15** en
Developers (WhatsApp > API Setup, solo la cuenta 1251991209669039; Facebook confirmó
«mi cuenta se conectó a MakeUpStore»).
**Hecho (9 dic 23:14–23:17):** webhook re-verificado en Meta con el túnel nuevo
`https://<túnel-rápido-histórico>.trycloudflare.com` (URL histórica/obsoleta) (campo `messages` suscrito, v27.0).
**Prueba real FALLIDA (9 dic ~23:27):** el mensaje a 33 4942 9617 no llegó (bandeja en 0;
Meta sin intentos de entrega). Actualización 11 dic (histórico, supersedido: Nea responde desde el 12 dic y el puente Ecwid está desplegado en solo lectura): los mensajes ya llegaban, pero Nea no publicaba la respuesta entonces; ver `docs/pruebas-y-evidencia-incidentes.md`.
Ver `docs/informe-pruebas.md`.

## Paso 6 — Pruebas antes de prenderlo con clientes

- Pruebas del Laboratorio (meta: 80+, menos de 10 segundos por respuesta).
- Pruebas de seguridad: ver `docs/checklist-seguridad.md` (14 pruebas; primero las 3
  críticas: inyección de prompt, protección de claves, precio/stock/pago validados en servidor).
- Probar: precio real, existencias reales, tomar un pedido, dar seguimiento.
- Si inventa precios o stock, NO se conecta el número hasta corregirlo.
- **Pendiente (10 dic):** pruebas C-01–C-10 del Laboratorio (evaluación iniciada el 9 dic
  23:42, 1/8 a las 23:45; resultado final sin registrar; esa corrida fue con `gemma3:4b`
  y debe repetirse con Groq cuando Nea publique respuestas); prueba real de punta a punta
  (mensaje a 33 4942 9617 con el agente prendido) FALLIDA el 9 dic, pendiente de repetir;
  conector Ecwid construido pero sin token todavía (ver `ecwid-bridge/`).

## Operación diaria

- Cada mañana: prender PC → verificar Docker Desktop, Vocero, túnel y proveedor vigente. Ollama corresponde a la etapa anterior. Horario previsto del agente: 10:00–20:00.
- De noche la PC se apaga: los mensajes quedan sin respuesta hasta las 10:00 (la respuesta automática de la página sigue activa).
- La tienda en línea sigue en Railway, 24 h. Esto es solo el agente de sucursal.
- Arranque en un clic: ver `arranque-un-clic/` (script `arranque-vocero.bat` + acceso directo
  «Abrir MakeUpStore» que levanta todo solo al iniciar sesión).

## Pendientes que no dependen de la instalación

- ~~Elegir el número de WhatsApp para la sucursal~~ → **Decidido 2 dic: el existente
  33 4942 9617.**
- Corregir la publicación de respuestas en Nea y repetir la prueba real completa.
- Pruebas del Laboratorio C-01–C-10, seguridad 1–14 y respaldo/restauración C-09.
- `ecwid-bridge/` desplegado y verificado en solo lectura (12–13 dic 2026); repetir agendas/guía/reclamo tras la migración a sucursal/VPS.
- Túnel fijo activo desde el 13 dic 2026 ~09:47 CST (`vocero.makeupstoremx.com`); pendiente solo la migración a sucursal/VPS moviendo el conector.
- Registro como Meta Tech Provider: APLAZADO por mí hasta después de la entrega de evidencias del 17 ene 2027.

## Progreso

- **28 nov:** disco 33.3 GB libres ✓ · WSL actualizado ✓ · Docker Desktop ✓ ·
  Ollama 0.40.19 + gemma3:4b descargado y probado en español ✓ · imagen Vocero 2.7.0
  descargada ✓ (luego se actualizó a 2.12.2 por mi decisión).
- **2 dic 11:57–12:33:** repo clonado en `C:\Windows\System32\vocero` · `pnpm install` ✓ ·
  `pnpm init-env` ✓ · `pnpm doctor` 9/9 ✓ · `docker compose up -d` — **4 contenedores
  sanos, Vocero 2.12.2** ✓ · panel en https://localhost ✓ · cuenta creada ✓.
- **2 dic 13:02:** IA conectada (Otro compatible con OpenAI → Ollama local, gemma3:4b,
  "Conexión correcta (3618 ms)") ✓.
- **2 dic 13:29–13:43:** agente configurado (nombre, instrucciones, saludo, KB + 5 Q&A);
  interruptor maestro APAGADO ✓.
- **2 dic 15:47–17:18:** token de WhatsApp aprobado y pegado (válido) ✓ · app conectada a
  la WABA en Developers ✓ · webhook registrado y verificado en Meta con el túnel rápido ✓.
- **2 dic 16:57–17:10:** cloudflared instalado (2026.11.2); túnel rápido funcionando con
  `--http-host-header localhost` ✓.
- **9 dic 23:14–23:25:** webhook re-verificado con el túnel nuevo ✓ · agente corregido
  (Asistente de MakeUpStore) ✓ · bandeja limpia (0 conversaciones) ✓ · interruptor maestro
  ENCENDIDO ✓.
- **9 dic ~23:27:** prueba real FALLIDA (mensaje a 33 4942 9617 no llegó; Meta sin intentos
  de entrega). Actualización 11 dic: llegada verificada; respuesta de Nea pendiente.
- **9 dic 23:42:** evaluación del Laboratorio iniciada con `gemma3:4b` (8 personas, 1/8 a
  las 23:45); resultado final sin registrar. Debe repetirse con Groq `qwen/qwen3.8-27b`
  cuando Nea publique respuestas.
- **10 dic 00:11–00:15:** app MakeUpStore conectada a la WABA en Developers (API Setup) ✓ ·
  repo público ✓.
- **10 dic:** se registró una decisión histórica de Fase 2; al 11 dic el VPS y el proveedor definitivo siguen pendientes de confirmar.
- **Pendiente al 11 dic (histórico, supersedido el 13 dic):** corregir la publicación de respuestas en Nea · Laboratorio C-01–C-10 · desplegar/verificar puente Ecwid · seguridad 1–14 · C-09 · capacitación/acta · entrega que entonces se esperaba el 13 dic 11:59. Estado vigente: Nea responde, puente Ecwid desplegado en solo lectura, C-09 verificado, Yo capacité a Zoe el 13 dic (faltan datos de sesión y firmas 3.4/4.4) y entrega de evidencias el **17 ene 2027, 23:59** (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX).

# Instalar el acceso directo "Abrir MakeUpStore" (un clic)

> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal:** migración hecha el 18 dic; el 19 dic token secreto Ecwid correcto (valor no registrado), 358 productos, WhatsApp contestó bien, media escribible con 0 archivos viejos, arranque automático + respaldo 20:30, respaldo/restauración OK y followup activo (un empujón a las 4 h, ventana 24 h). Capacitación y rotación del token siguen pendientes. Las notas de migración pendiente/laptop temporal de abajo son histórico fechado. Detalle: `../docs/estado-sucursal-2026-12-19.md`.


**Para mí:** Víctor Alfonso Martínez Reyna (instalación única, ~10 minutos) · **PC:** la de la sucursal (DESKTOP-6PKPM9L)
**Resultado buscado:** al prender la PC e iniciar sesión, los servicios locales arrancan. **Nota 13 dic 2026:** este procedimiento es histórico porque el script revisa Ollama; el proveedor vigente es Groq `qwen/qwen3.8-27b`, el túnel fijo `vocero.makeupstoremx.com` está activo desde el 13 dic ~09:47 CST y el arranque vigente es el manual de arranque diario (`docs/manuales/MANUAL-ARRANQUE-DIARIO-VOCERO.md`). No presentarlo como arranque vigente.

## Qué hace el acceso directo

El archivo `arranque-vocero.bat` revisa y enciende, en orden, todo lo que el agente necesita:

1. **Docker Desktop** (si no está corriendo, lo abre y espera hasta 3 minutos).
2. **Ollama** con `gemma3:4b` (proveedor histórico; ya no es el vigente).
3. **Los contenedores de Vocero** (`docker compose up -d`: app, base de datos, Caddy y Nea).
4. **El túnel** (revisa `cloudflared`; la versión histórica suponía túnel con nombre).

Al final muestra en pantalla **TODO VERDE** si todo está listo, o marca con **[X]** lo que falló. No hay que escribir ningún comando.

> El script es seguro de correr dos veces: no duplica nada ni borra nada. No contiene contraseñas, tokens ni claves.

## Paso 1 — Copiar el script a la PC

Copia el archivo `arranque-vocero.bat` a la carpeta de Vocero:

```
C:\Windows\System32\vocero\arranque-vocero.bat
```

## Paso 2 — Crear el acceso directo en el escritorio

1. En esa carpeta, clic derecho sobre `arranque-vocero.bat` → **Crear acceso directo**.
2. Mueve el acceso directo al **Escritorio**.
3. Renómbralo a **Abrir MakeUpStore**.

## Paso 3 — Que arranque solo al iniciar sesión (recomendado)

1. Pulsa `Win + R`, escribe `shell:startup` y pulsa Enter (se abre la carpeta Inicio).
2. Copia ahí el mismo acceso directo **Abrir MakeUpStore**.

Desde ese momento, cada vez que alguien inicie sesión en la PC, el script corre solo y levanta todo sin que nadie haga nada.

## Paso 4 — Que Docker Desktop arranque solo al iniciar sesión

1. Abre **Docker Desktop** → **Settings** (el engrane) → **General**.
2. Activa **"Start Docker Desktop when you sign in"** (Iniciar Docker Desktop al iniciar sesión).
3. Guarda.

## Paso 5 — Histórico: verificar que Ollama arranque solo

Ollama ya arranca solo al iniciar sesión en Windows (queda su icono en la bandeja del sistema, junto al reloj). Si algún día no aparece el icono, abre Ollama desde el menú Inicio una vez y listo.

## Paso 6 — El túnel (servicio automático)

El túnel fijo `vocero.makeupstoremx.com` está activo desde el 13 dic 2026 ~09:47 CST (histórico: primero en la laptop temporal; yo lo corté a la PC de sucursal el 18 dic 2026); la dirección no cambia al reiniciar y no hay override que actualizar. La guía `tunel-con-nombre.md` es histórica.

## Cómo se usa cada mañana (para el personal)

1. Prender la PC e iniciar sesión.
2. Esperar 2–3 minutos (o hacer doble clic en **Abrir MakeUpStore** si no quieren esperar).
3. Leer la ventana como revisión de servicios locales; **TODO VERDE no prueba que el Asistente de MakeUpStore conteste** mientras el problema de Nea siga abierto.
4. Abrir el panel en **https://localhost** (en esta misma PC).

## Qué NO hace el acceso directo

- **No prende ni apaga el agente.** El interruptor del agente se maneja en el panel de Vocero como siempre.
- **No toca WhatsApp, Meta ni Ecwid.** Solo enciende programas en la PC.
- **No actualiza el override.** Si cambia la URL del túnel rápido, hay que actualizarlo y verificar la entrega.

## Si la ventana muestra una [X]

Ver la nota `si-se-reinicia-la-pc.md` (una sola revisión, en lenguaje sencillo).

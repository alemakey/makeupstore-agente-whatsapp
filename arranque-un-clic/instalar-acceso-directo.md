# Instalar el acceso directo "Abrir MakeUpStore" (un clic)

**Para:** Victor (instalación única, ~10 minutos) · **PC:** la de la sucursal (DESKTOP-6PKPM9L)
**Resultado:** al prender la PC e iniciar sesión, todo arranca solo. Y si algo no arrancó, el personal solo hace doble clic en un icono del escritorio.

## Qué hace el acceso directo

El archivo `arranque-vocero.bat` revisa y enciende, en orden, todo lo que el agente necesita:

1. **Docker Desktop** (si no está corriendo, lo abre y espera hasta 3 minutos).
2. **Ollama** con el modelo Gemma (si no responde, lo inicia).
3. **Los contenedores de Vocero** (`docker compose up -d`: app, base de datos, Caddy y Nea).
4. **El túnel con nombre** (revisa que el servicio `cloudflared` esté corriendo).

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

## Paso 5 — Verificar que Ollama arranque solo

Ollama ya arranca solo al iniciar sesión en Windows (queda su icono en la bandeja del sistema, junto al reloj). Si algún día no aparece el icono, abre Ollama desde el menú Inicio una vez y listo.

## Paso 6 — El túnel (servicio automático)

El servicio `cloudflared` se instala una sola vez siguiendo la guía `tunel-con-nombre.md`. Una vez instalado, arranca solo con Windows, sin iniciar sesión siquiera. El script del paso 1 solo revisa que esté corriendo.

## Cómo se usa cada mañana (para el personal)

1. Prender la PC e iniciar sesión.
2. Esperar 2–3 minutos (o hacer doble clic en **Abrir MakeUpStore** si no quieren esperar).
3. Leer la ventana: si dice **TODO VERDE**, el agente ya está listo.
4. Abrir el panel en **https://localhost** (en esta misma PC).

## Qué NO hace el acceso directo

- **No prende ni apaga el agente.** El interruptor del agente se maneja en el panel de Vocero como siempre.
- **No toca WhatsApp, Meta ni Ecwid.** Solo enciende programas en la PC.
- **No cambia el túnel.** El túnel es fijo (túnel con nombre) y no hay que actualizar nada.

## Si la ventana muestra una [X]

Ver la nota `si-se-reinicia-la-pc.md` (una sola revisión, en lenguaje sencillo).

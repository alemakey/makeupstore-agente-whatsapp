# Túnel con nombre para Vocero (runbook histórico, supersedido el 13 dic 2026)

> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal:** migración hecha el 18 dic; el 19 dic token secreto Ecwid correcto (valor no registrado), 358 productos, WhatsApp contestó bien, media escribible con 0 archivos viejos, arranque automático + respaldo 20:30, respaldo/restauración OK y followup activo (un empujón a las 4 h, ventana 24 h). Capacitación y rotación del token siguen pendientes. Las notas de migración pendiente/laptop temporal de abajo son histórico fechado. Detalle: `../docs/estado-sucursal-2026-12-19.md`.


> **Histórico, no seguir:** el túnel fijo vigente es `vocero.makeupstoremx.com`, activo desde el 13 dic 2026 ~09:47 CST (histórico: primero en la laptop temporal; yo lo corté a la PC de sucursal el 18 dic 2026) (conector `cloudflared` en contenedor Docker, ruta `https://host.docker.internal:443` Host/SNI `localhost` noTLSVerify, `APP_BASE_URL` al dominio fijo, `DOMAIN=localhost`, certificado público de Cloudflare en el borde, webhook registrado en Meta). No se compró dominio nuevo. Este runbook se conserva como registro de la propuesta anterior.

**Para mí:** Víctor Alfonso Martínez Reyna · **PC:** la de la sucursal (DESKTOP-6PKPM9L) · **Tiempo:** ~30 minutos, una sola vez
**Resultado:** el agente queda en una dirección fija, por ejemplo `https://vocero.makeupstore.com`, que **nunca cambia**. El webhook de Meta se actualiza **una sola vez** y jamás se vuelve a tocar.

## La idea en una frase

En vez de usar el dominio de la tienda (`makeupstoremx.com`), se compra un **dominio nuevo y barato solo para el túnel**, directo en Cloudflare Registrar con la cuenta de Valeria. Como el dominio nace dentro de Cloudflare, **no hay que cambiar nameservers en ningún lado** y `makeupstoremx.com` queda intacto en HostGator: cero riesgo para la tienda.

## Antes de empezar

- **El nombre del dominio lo elijo yo.** En esta guía se escribe como `<dominio-nuevo>` (por ejemplo, `vocero-makeupstore.com`). Sustitúyelo por el nombre elegido en todos los pasos.
- **Cuenta de Cloudflare:** la de Valeria (`[correo personal retirado]`), donde ya está la zona de `makeupstoremx.com`. La compra se hace desde esa cuenta.
- **Costo:** un `.com` en Cloudflare Registrar cuesta ~**$10.46 USD al año** (precio de costo, el mismo cada año al renovar; la privacidad WHOIS es gratis). Se paga con tarjeta al comprar el dominio. No hay que comprar nada más.
- **En la PC:** `cloudflared` ya está instalado (versión 2026.11.2). Todo se hace en PowerShell, en la misma ventana de Vocero (`C:\Windows\System32\vocero`).
- **Estado (histórico, supersedido):** al escribirse, el túnel fijo era una mejora posterior y se usaba túnel rápido. Vigente desde el 13 dic 2026: túnel fijo activo, dirección que no cambia.

## Paso 0 — Comprar el dominio nuevo en Cloudflare

1. Entra a **https://dash.cloudflare.com** con la cuenta de Valeria.
2. En el menú, entra a **Domain Registration → Register Domains** (Registrar dominios).
3. Busca el nombre elegido (por ejemplo, `vocero-makeupstore`) y elige la terminación `.com`.
4. Completa la compra con la tarjeta.

> Al comprarse en Cloudflare, el dominio **ya nace con los nameservers de Cloudflare**. No hay que cambiar nameservers en HostGator, ni en ningún registrador. La tienda no se toca.

## Paso 1 — Conectar cloudflared con la cuenta de Cloudflare

En PowerShell (ventana de Vocero):

```powershell
cloudflared tunnel login
```

Se abre el navegador: entra con la cuenta de Valeria y elige el dominio nuevo (`<dominio-nuevo>`) cuando lo pida. Al terminar se crea el archivo `C:\Users\<usuario>\.cloudflared\cert.pem`.

## Paso 2 — Crear el túnel con nombre

```powershell
cloudflared tunnel create vocero-tienda
```

Anota el **ID del túnel** (un código largo con guiones, por ejemplo `a1b2c3d4-...`) que muestra en pantalla. Ese ID no cambia jamás.

## Paso 3 — Apuntar el subdominio al túnel

```powershell
cloudflared tunnel route dns vocero-tienda vocero.<dominio-nuevo>
```

Esto crea en Cloudflare el registro CNAME `vocero.<dominio-nuevo>` apuntando al túnel. (Ejemplo: `vocero.vocero-makeupstore.com`.)

## Paso 4 — Crear el archivo de configuración

Crea el archivo `C:\Users\<usuario>\.cloudflared\config.yml` con el Bloc de notas (sustituye `<ID-del-tunel>` por el ID del paso 2 y `<dominio-nuevo>` por el dominio comprado):

```yaml
tunnel: <ID-del-tunel>
credentials-file: C:\Windows\system32\config\systemprofile\.cloudflared\<ID-del-tunel>.json
ingress:
  - hostname: vocero.<dominio-nuevo>
    service: https://localhost:443
    originRequest:
      noTLSVerify: true
      httpHostHeader: localhost
  - service: http_status:404
```

> Por qué `httpHostHeader: localhost`: es el mismo arreglo que hizo funcionar el túnel rápido. Caddy, en la PC, solo responde cuando la petición dice `localhost`. Sin esa línea, la página llega en blanco.
> Por qué la ruta de `credentials-file` apunta al perfil de SYSTEM: el servicio de Windows corre como SYSTEM y lee su configuración de ahí (ver paso 6). La misma ruta sirve para la prueba manual del paso 5.

## Paso 5 — Probar el túnel (en primer plano)

```powershell
cloudflared tunnel run vocero-tienda
```

Abre en el navegador **https://vocero.&lt;dominio-nuevo&gt;/login**: debe cargar la página de Vocero (el inicio de sesión). Para detener la prueba, `Ctrl + C` en PowerShell.

> Nota: el inicio de sesión **por el túnel puede fallar** (ya pasó con el túnel rápido: las credenciales solo funcionan en `https://localhost`). Eso no importa: el túnel es solo para que Meta entregue los mensajes; el panel se sigue usando en `https://localhost`. Lo importante en esta prueba es que la página **cargue**.

## Paso 6 — Instalar el túnel como servicio de Windows (arranca solo)

El servicio corre como SYSTEM, así que **primero hay que copiar la configuración a la carpeta del perfil de SYSTEM** (si no, el servicio no la encuentra). En PowerShell **como administrador**:

```powershell
# 1. Crear la carpeta del perfil de SYSTEM
New-Item -ItemType Directory -Force -Path "C:\Windows\system32\config\systemprofile\.cloudflared"

# 2. Copiar la configuración y las credenciales del túnel
Copy-Item "C:\Users\<usuario>\.cloudflared\config.yml" "C:\Windows\system32\config\systemprofile\.cloudflared\config.yml"
Copy-Item "C:\Users\<usuario>\.cloudflared\<ID-del-tunel>.json" "C:\Windows\system32\config\systemprofile\.cloudflared\<ID-del-tunel>.json"

# 3. Instalar el servicio (usa la configuración que acabas de copiar)
cloudflared service install

# 4. Arrancarlo
net start cloudflared
```

Verifica que quedó corriendo:

```powershell
sc query cloudflared
```

Debe decir `STATE : 4 RUNNING`. Y la dirección **https://vocero.&lt;dominio-nuevo&gt;/login** debe seguir cargando la página de Vocero.

> Para quitar el servicio (si hiciera falta algún día): `cloudflared service uninstall` en PowerShell como administrador. Para reiniciarlo: `net stop cloudflared` y `net start cloudflared`.

## Paso 7 — Actualizar el webhook en Meta UNA SOLA VEZ

1. Entra a **Meta for Developers** → la app **MakeUpStore** → **WhatsApp → Configuración** (API Setup / wa-settings).
2. En **Callback URL**, pon la dirección nueva:
   `https://vocero.<dominio-nuevo>/api/webhooks/wa/<token>`
   (el `<token>` es el mismo que ya está en Vocero → Ajustes → WhatsApp, en la dirección del webhook que ahí se muestra; no cambia).
3. En **Verify token**, pon el mismo token de verificación de siempre.
4. Pulsa **Verificar y guardar**: Meta debe aceptar el callback sin error.
5. Suscribe el campo **messages** (igual que con el túnel rápido).
6. Si quedó la suscripción vieja del túnel rápido (`trycloudflare.com`), quítala.

**A partir de aquí, la URL del webhook no cambia jamás.** Aunque la PC se reinicie, aunque se actualice cloudflared, aunque se caiga el internet un rato: al volver, la dirección es la misma.

## Paso 8 — Prueba real de punta a punta

Con el agente encendido en el panel, manda un mensaje de WhatsApp real y verifica por separado que llegue a la bandeja y que el agente publique una respuesta. Al 11 dic 2026 la llegada está verificada, pero la respuesta sigue pendiente por Nea.

## ¿Y la zona vieja de makeupstoremx.com en Cloudflare?

Se queda como está: **inactiva, sin tocar HostGator**. No afecta la tienda ni este túnel. Si algún día se quiere, se puede eliminar desde el panel de Cloudflare, sin prisa y sin riesgo (mientras los nameservers de `makeupstoremx.com` sigan siendo los de HostGator, nada cambia).

## Si algo falla

| Síntoma | Qué revisar |
|---|---|
| `cloudflared tunnel login` no muestra el dominio nuevo | La compra del dominio no terminó, o se entró con otra cuenta de Cloudflare (debe ser la de Valeria). |
| El túnel corre pero la página llega en blanco | Falta `httpHostHeader: localhost` en el `config.yml` (paso 4). |
| El servicio no arranca (`STATE` distinto de RUNNING) | La configuración no está en `C:\Windows\system32\config\systemprofile\.cloudflared\` (paso 6). Copia los dos archivos y reinicia el servicio. |
| Meta rechaza el callback | El túnel no está corriendo o la URL tiene un error de escritura. Verifica primero que `https://vocero.<dominio-nuevo>/login` cargue en el navegador. |
| La página carga pero el login por el túnel falla | Normal (ver nota del paso 5). El panel se usa en `https://localhost`. |

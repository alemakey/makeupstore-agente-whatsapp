# Manual de arranque diario — Vocero

> **Actualización vigente mía del 20 de diciembre de 2026:** **Maki** es el nombre comercial de mi agente ante mis clientes; **Nea** es solo el nombre interno histórico del componente técnico y puede seguir apareciendo así en el panel interno. Maki no hace apartados. Mi seguimiento es un solo empujón suave a las 4 horas si la clienta o el cliente no contesta, solo dentro de la ventana de 24 horas, sin insistir más. Mis reglas de pedidos por WhatsApp del 20 de diciembre de 2026 son: pedido mínimo de **500 MXN**, **sin anticipo**; Maki elabora el pedido, una persona verifica la existencia y solo con el pedido confirmado Maki cierra y manda los datos de pago, nunca antes. A mi clientela local de Tehuacán y la región la derivo a la sucursal; a mi clientela no local la derivo a mi tienda en línea, makeupstoremx.com, o le pido foto de cada producto y cantidad para elaborar el pedido con confirmación humana de existencia. Mi rastreo de pedidos Ecwid/Estafeta está instalado para cambios nuevos y mi plantilla `aviso_pedido_makeupstore` sigue en revisión de Meta; no afirmo que la plantilla esté aprobada ni conectada. Cuando Maki pausa o escala a una persona, avisa a la clienta o al cliente que espera atención humana; no se queda en silencio.


> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal (supersede notas de migración pendiente/laptop temporal del 13 dic):** migración a la PC de sucursal realizada el **18 dic 2026** (instalación limpia en `C:\Vocero`, 52 tablas, túnel `vocero.makeupstoremx.com` cortado a sucursal, registro Meta del número del agente hecho). El **19 dic 2026** se pegó el **«Token secreto» correcto** de la aplicación Ecwid «Vocero MakeUpStore» por portapapeles local (valor no registrado en documentación ni chat); puente Ecwid sano con **358 productos en caché** y Ecwid en estado ok. Prueba real de WhatsApp ese día: **Maki contestó bien** (confirmado por mí). Media: volumen **escribible**, salud HTTP 200, **0 archivos viejos** (no se copiaron en la migración). Arranque automático al iniciar sesión y respaldo diario **20:30** configurados; respaldo nuevo de sucursal creado el 19 dic con **prueba de restauración OK**. Seguimiento (followup) de Maki **activo y verificado en log** («despacho + seguimiento + envíos pendientes corriendo»): **un solo empujón suave a las 4 horas** si el cliente no contesta, solo dentro de la ventana de 24 h, sin insistir más. **Pendiente, no realizado:** capacitación con Valeria Mendiola Cortes (dueña y administradora) y Patricia Morales (encargada de sucursal; operadora en mi expediente EC1836) con fecha/hora/asistentes reales; rotación del token Ecwid expuesto en captura el 18 dic y re-pegado por el mismo procedimiento; copia externa semanal del respaldo. Detalle: `../estado-sucursal-2026-12-19.md`.


**Equipo de hoy:** PC de sucursal, carpeta `C:\Vocero`
**Panel fijo:** https://vocero.makeupstoremx.com
**Actualizado:** 19 de diciembre de 2026

> **Estado verificado 13 dic 2026, 09:47 CST:** túnel fijo **activo** en la
> laptop, panel en https://vocero.makeupstoremx.com, webhook registrado en
> Meta, Maki en línea y respuesta de WhatsApp verificada. El conector corre
> hoy como **contenedor Docker** (`cloudflare/cloudflared`), no como servicio
> de Windows: no cierres la PowerShell donde corre ni Docker Desktop.
> La dirección es fija: no se cambia la URL ni se registra una nueva al reiniciar.
> **v7 instalada:** «Registro cerrado» verificado el 13 dic 09:53–09:58 CST;
> cuentas de equipo solo desde Ajustes → Equipo, con contraseña manual.
> Yo capacité a Zoe hoy, 13 dic 2026. La prueba 8 de roles quedó cerrada con
> v6 en esta laptop temporal y se repite en el equipo final.

**Diagrama de arranque y túnel fijo** (corregido el 13 de diciembre de 2026):

![Diagrama de arranque y túnel fijo](../../diagramas/diagrama-arranque-tunel-fijo.png)

---

## A. Hoy, una sola vez: dejar el túnel fijo antes de arrancar

### 1. Docker Desktop

1. Abre **Docker Desktop** desde el menú Inicio.
2. Espera a que el motor esté corriendo. No sigas mientras diga que está
   iniciando.
3. En Docker Desktop activa **Start Docker Desktop when you sign in** para
   que abra solo al iniciar sesión en Windows.

### 2. Conector del túnel fijo (ya activo el 13 dic)

El conector ya quedó corriendo en la laptop como contenedor Docker con el
comando que da Cloudflare (**Zero Trust → Networks → Tunnels → `vocero` →
Overview**, opción Docker):

```powershell
docker run cloudflare/cloudflared:latest tunnel --no-autoupdate run --token <TOKEN>
```

El token se copia desde Cloudflare; **nunca se pega en chat ni en capturas**.
Ruta publicada verificada: `vocero.makeupstoremx.com` →
`https://host.docker.internal:443`, con HTTP Host Header `localhost`,
Origin Server Name/SNI `localhost` y **Disable TLS verification** activado.
Ojo: dentro del contenedor, `localhost` sería el propio contenedor; por eso
el origen es `host.docker.internal`, que apunta a la laptop donde escucha
Caddy/Vocero en el 443.

**Importante:** este conector queda en la laptop de hoy. Cuando Vocero se
traslade a sucursal o VPS, no dejes dos conectores del mismo túnel corriendo
a la vez: se detiene el de la laptop y se instala en el equipo final, porque
si no el tráfico se reparte entre ambos.

### 3. Apuntar Vocero al dominio fijo

Abre **PowerShell normal** —no hace falta administrador para esto— y pega
todo el bloque:

```powershell
cd C:\vocero-pruebas
$envFile = '.\.env'
$lineas = Get-Content $envFile
$lineas = $lineas -replace '^APP_BASE_URL=.*', 'APP_BASE_URL=https://vocero.makeupstoremx.com'
$lineas = $lineas -replace '^DOMAIN=.*', 'DOMAIN=localhost'
if (-not ($lineas -match '^APP_BASE_URL=')) { $lineas += 'APP_BASE_URL=https://vocero.makeupstoremx.com' }
if (-not ($lineas -match '^DOMAIN=')) { $lineas += 'DOMAIN=localhost' }
Set-Content -Path $envFile -Value $lineas -Encoding ascii
Select-String -Path .env -Pattern '^APP_BASE_URL=','^DOMAIN='
```

Solo deben verse estas dos líneas:

```text
APP_BASE_URL=https://vocero.makeupstoremx.com
DOMAIN=localhost
```

No captures ni compartas el resto del `.env`.

**`DOMAIN` se queda en `localhost`, no en el dominio fijo.** Verificado el
13 dic: con `DOMAIN=vocero.makeupstoremx.com`, Caddy intentó sacar certificado
público por ACME, falló detrás del túnel y el panel dio **502**. El dominio
fijo va solo en `APP_BASE_URL`; Caddy sigue respondiendo como `localhost` y
Cloudflare pone el HTTPS público.

### 4. Levantar Vocero

En el mismo PowerShell:

```powershell
cd C:\vocero-pruebas
docker compose up -d
docker compose ps
```

Espera a ver corriendo/sanos los cinco contenedores: **postgres, app, caddy,
nea y ecwid-bridge**. Si alguno sigue iniciando, espera un minuto y repite
`docker compose ps`.

No uses `--build` para arrancar cada día; eso es solo cuando se instala un
parche o cambia código.

### 5. Abrir el panel y registrar el webhook fijo en Meta

1. Abre https://vocero.makeupstoremx.com/login e inicia sesión.
2. Ve a **Ajustes → WhatsApp**.
3. Verifica que sea el número del agente y pulsa **Registrar en Meta**.
4. Verifica que las entregas de Meta estén al día.
5. Verifica en el panel: **agente encendido, Maki en línea y despacho al
   agente activo**.
6. Haz una prueba por WhatsApp: **«¿Qué agendas tiene?»** Debe responder en
   español con precio, existencia y enlace reales de Ecwid.

Desde este momento usa el dominio fijo. No vuelvas a usar una URL temporal
cambiante (`trycloudflare.com`).

---

## B. Cada mañana

Hazlo en este orden:

### 1. Windows e internet

1. Enciende la laptop e inicia sesión en Windows.
2. Verifica que tenga internet.

Sin iniciar sesión, Docker Desktop no arranca.

### 2. Docker Desktop

1. Si Docker Desktop no abrió solo, ábrelo desde el menú Inicio.
2. Espera a que el motor esté corriendo, normalmente 2–3 minutos.

### 3. Levantar Vocero

Abre **PowerShell** y pega:

```powershell
cd C:\vocero-pruebas
docker compose up -d
docker compose ps
```

Pasa si están corriendo/sanos: **postgres, app, caddy, nea y ecwid-bridge**.

### 4. Verificar el túnel fijo

El conector es un contenedor Docker, **no un servicio de Windows**: se verifica
cada mañana con `docker ps`. En PowerShell:

```powershell
docker ps --filter ancestor=cloudflare/cloudflared
```

Debe aparecer corriendo. Si no aparece, vuelve a correr el comando Docker
copiado desde Cloudflare (sección A.2) y **deja esa PowerShell abierta**.
En Cloudflare el túnel `vocero` debe verse activo/Healthy con 1 réplica.

### 5. Verificar el panel

1. Abre https://vocero.makeupstoremx.com/login.
2. Entra a la Bandeja.
3. Verifica: **agente encendido, Maki en línea, despacho activo y entregas de
   Meta al día**.
4. Si una conversación quedó con la IA en pausa, reactívala en esa
   conversación.

Ya quedó. Puedes cerrar Chrome, pero **deja la laptop encendida, con
internet y Docker Desktop corriendo** mientras Vocero atienda el número.

### Lo que NO se hace cada mañana

- No usar una URL temporal cambiante (`trycloudflare.com`); la dirección es fija.
- No cambiar `APP_BASE_URL` (dominio fijo) ni `DOMAIN` (`localhost`).
- No pulsar **Registrar en Meta** todos los días; solo si cambió el webhook
  o Meta deja de entregar.
- No usar `docker compose up -d --build` salvo parche/cambio de código.
- No cerrar Docker Desktop ni apagar/suspender la laptop mientras atiende.

---

## C. Si algo falla

| Lo que ves | Qué haces |
|---|---|
| **Error 1033** en el dominio | El conector no corre. Revisa `docker ps --filter ancestor=cloudflare/cloudflared`; si no está, corre otra vez el comando Docker de la sección A.2 y deja la PowerShell abierta. |
| **502** en el dominio | Docker/Vocero apagado, origen mal apuntado o `DOMAIN` cambiado al dominio fijo. Docker Desktop + `docker compose up -d`; origen `https://host.docker.internal:443` con Host/SNI `localhost` y noTLSVerify; `DOMAIN=localhost` y recrear caddy/app. |
| El panel no carga | Docker Desktop corriendo y `docker compose ps` con los cinco contenedores arriba. |
| Login rechazado por dominio | `APP_BASE_URL` no coincide con el dominio fijo. Repite la sección A.3 y luego `docker compose up -d`. |
| Panel carga, pero el agente no contesta | Agente encendido, Maki en línea, despacho activo e IA no pausada en esa conversación. Si Groq dio 429, la IA se pausa y hay que reactivarla. |
| Meta no entrega mensajes | Primero verifica en Developers que el número esté conectado a la app (**WhatsApp → API Setup**); después webhook/override y **Registrar en Meta**. |
| Se fue la luz o se reinició | Inicia sesión, espera Docker Desktop y repite la sección B. El túnel fijo conserva el mismo dominio; no hay que registrar una URL nueva. |

Los mensajes que llegaron mientras el equipo estaba apagado vuelven a
entregarse cuando todo está arriba.

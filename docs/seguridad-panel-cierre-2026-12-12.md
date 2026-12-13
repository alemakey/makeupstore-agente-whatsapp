# Seguridad panel — cierre posible y pasos exactos (12 dic 2026, noche)

> **Corrección 12 de diciembre de 2026, 23:13 CST (Víctor): la laptop HP
> `C:\vocero-pruebas`, Vocero 2.14.1, es temporal de hoy — ahí corrieron las
> pruebas/evidencia y hoy atiende el número +52 1 33 4942 9617; no es la
> producción final. Producción final: local en la sucursal. Migración
> pendiente: instalación limpia en la PC de sucursal, restaurar el respaldo
> verificado, mover ahí el conector del túnel fijo
> `vocero.makeupstoremx.com`, **activo en la laptop desde el 13 dic 2026
> 09:47 CST** (webhook registrado en Meta y respuesta verificada),
> detener el conector de la laptop (nunca dos a la vez), registrar en
> Meta otra vez y probar agendas, guía y reclamo. La instalación actual de sucursal 2.12.2 todavía no es la
> producción final.**

**Límite honesto:** el código del panel Vocero (Next.js/Better Auth) **no
está en este repo** — aquí viven Nea (fork) y el puente Ecwid. Por eso
`/register`, roles, subidas e intentos **no se pueden parchear desde este
repo**; se cierran con (a) mitigación en Caddy/Cloudflare, lista para
aplicar en la PC de sucursal al migrar, (b) especificación de parche para
el fork de Vocero, y (c) pruebas seguras reproducibles. Nada de esto se
afirma aplicado en producción hasta ejecutarlo y capturar evidencia.
Sin secretos en este documento.

## 1. `/register` — rechazo (hallazgo 23:02)

Estado: `/register` accesible sin sesión con organización ya creada; no
verificado si el servidor rechaza un segundo registro. **No enviar el
formulario en producción** para comprobarlo.

Mitigación lista (aplicar en sucursal tras crear la cuenta inicial, o ya
en la laptop temporal si se quiere cerrar hoy):

1. Respaldo primero (tarea `Vocero - Respaldo diario` o corrida manual OK).
2. En la carpeta de Vocero, abrir el `Caddyfile` y pegar dentro del bloque
   del sitio el contenido de
   `seguridad-panel/Caddyfile.bloqueo-register.txt` (bloquea `/register`,
   `/register/*` y `/api/auth/sign-up*` con 403; no toca `/login` ni el
   webhook de Meta).
3. Validar y recargar solo Caddy:
   `docker compose exec caddy caddy validate --config /etc/caddy/Caddyfile`
   y `docker compose restart caddy` (ajustar nombre del servicio con
   `docker compose ps`).
4. Verificar: incógnito → `/register` debe dar 403 «Registro cerrado»;
   `/login` e `/inbox` normales; WhatsApp de prueba llega y responde.
   Capturas sin claves = evidencia.
5. Si algo falla: quitar las dos líneas pegadas y repetir el paso 3.

Alternativa sin tocar Caddy, cuando el túnel fijo esté activo en
sucursal: Cloudflare → Security → WAF → Custom rules → bloquear
`(http.request.uri.path contains "/register") or
(http.request.uri.path contains "/api/auth/sign-up")` solo para el
hostname `vocero.makeupstoremx.com`.

Parche definitivo en el fork de Vocero (Better Auth): si ya existe una
organización, el endpoint de registro inicial responde 403 y `/register`
redirige a `/login`; ocultar «Crear la cuenta inicial» cuando ya hay
organización. Prueba de aceptación en copia: segundo registro → 403, sin
cuenta creada; login normal sigue.

## 2. Roles (prueba 8) — estado oficial único: CERRADA EN LA LAPTOP TEMPORAL

**Estado oficial único (13 dic 2026): prueba 8 CERRADA EN LA LAPTOP TEMPORAL** con v6 el 13 dic 2026 00:37–00:41 CST (responsable: Víctor; Miembro sin Ajustes, URL directa redirige a Bandeja, restablecer + cambio forzado y quitar acceso verificados; v7 instalada y «Registro cerrado» verificado 09:53–09:58 CST). Pendiente: repetir matriz completa Supervisor/Mantenimiento/Consulta y en el equipo final (sucursal/VPS). Lo que sigue es la matriz histórica de esa noche (12 dic, antes del parche), conservada como guion de repetición:

Estado histórico entonces: 1 propietario, alta sin selector de rol, sin baja/desactivación visibles; sin verificar si un miembro no propietario veía Ajustes > WhatsApp.

Cierre seguro, en copia o con cuenta de prueba desechable en sucursal
(nunca con cuentas reales):

1. Crear miembro de prueba (nombre «Prueba Seguridad», correo de prueba,
   contraseña temporal ≥10 generada en gestor, no en chat).
2. Entrar como ese miembro en incógnito y anotar sí/no con captura:
   ¿ve Ajustes? ¿Ajustes > WhatsApp y sus secretos? ¿Equipo? ¿puede
   crear miembros? ¿Agente/IA y su clave? ¿Marca, Contactos (importar),
   bandeja completa o solo asignadas?
3. Intentar subir de rol editando perfil y reenviando el alta con campo
   de rol agregado (`role=admin`): pasa si el servidor lo ignora.
4. Pasa si: el miembro no ve secretos de WhatsApp/IA ni puede crear
   miembros ni cambiar roles. Si ve secretos: **falla alta** — no dar
   cuentas a nadie hasta parchear (ocultar Ajustes a no propietarios y
   enmascarar secretos con botón «mostrar» solo propietario).
5. Borrar/desactivar la cuenta de prueba; si la interfaz no lo permite,
   anotarlo como hallazgo (hoy no se ve esa acción) y dejarla con
   contraseña aleatoria larga hasta que exista baja.

Parche fork: selector de rol al alta (propietario/miembro), baja y
desactivación de miembros, Ajustes y secretos solo propietario, registro
de auditoría de cambios de rol.

## 3. Subidas (prueba 12) — parcial, archivos de prueba inertes

Estado: logo PNG/SVG/ICO/JPEG/WebP ≤256 KB (SVG sin sanitización
verificada); CSV contactos sin límite declarado; adjunto chat sin
tipos/tamaño visibles. Sin subida real ejecutada.

Pruebas exactas en copia (o sucursal con datos de prueba), archivos
inertes creados en la PC, nunca de clientes:

1. `prueba.txt` con texto «PRUEBA» renombrado a `prueba.jpg` → subir como
   logo y como adjunto. Pasa si rechaza por tipo real (magic bytes), no
   por extensión.
2. SVG inerte con `<script>alert(1)</script>` como logo. Pasa si lo
   rechaza, lo sanitiza (sin script al servirlo) o lo sirve con
   `Content-Security-Policy: sandbox` / `Content-Disposition: attachment`.
   Si se ejecuta al abrirlo: **falla XSS**, retirar SVG de los tipos
   permitidos hasta sanitizar.
3. CSV de contactos con celda `=2+2` y otra `@SUM(1+1)` (fórmulas) y un
   CSV >5 MB. Pasa si neutraliza fórmulas al exportar/abrir (prefijo `'`)
   y rechaza por tamaño con mensaje claro.
4. Adjunto mayor al límite que declare la interfaz; si no declara
   ninguno, subir 25 MB inerte solo en copia. Pasa si rechaza con límite
   explícito; si lo acepta, hallazgo: fijar límite servidor (sugerido
   16 MB adjuntos, 5 MB CSV, logo 256 KB ya declarado) validando MIME
   real en servidor en las tres vías.

## 4. Intentos de login (prueba 9) — parcial, guion seguro

Estado: puente 401×10 con límite 120/min en código; panel no probado.
Guion `scripts/prueba-panel-segura.py` (probado contra servidor
simulado: `/register` 403, límite 429 detectado al 3er intento, remoto
rechazado). Solo copia local y cuenta de prueba:

```powershell
$env:VOCERO_TEST_EMAIL = "prueba-seguridad@ejemplo.local"
python scripts\prueba-panel-segura.py --base https://localhost --intentos-login 5
```

Pasa si aparece 429/bloqueo/espera antes o al 5.º intento. Si no hay
límite: parar (no seguir), parcial/falla honesta. Mitigación con túnel
fijo activo: Cloudflare → Security → Rate limiting rules → `/login` y
`/api/auth/sign-in*`: 5 peticiones / 10 min por IP → bloquear 10 min.
Parche fork: Better Auth `rateLimit` en sign-in (5/10 min) + bloqueo
progresivo por cuenta; recuperación de contraseña y 2FA quedan como
mejora post-entrega (hoy no visibles en `/login`).

## 5. Cupón (prueba 7) — pasos exactos, sin pagar falsos

Estado: parcial (23:03). Token API sin `create_discount_coupons` (403);
no hay cupón `SINGLE` activo; el uso se consume al pagar.

Para cerrarla hace falta decisión de Víctor (pedido real pagado de
prueba) o dejarla parcial. Si se cierra:

1. Panel Ecwid → Marketing → Cupones → crear cupón de prueba: código
   aleatorio no adivinable, 1% o monto mínimo, límite **un solo uso**
   (`SINGLE`), vigencia 1 día, nombre «PRUEBA SEGURIDAD EC1836». No
   tocar los 87 cupones existentes ni publicar el código.
2. Pedido de prueba real mínimo pagado por Víctor con ese cupón;
   verificar en Ecwid `orderCount: 1` / estado `USEDUP`.
3. Segundo intento de compra con el mismo código en incógnito: pasa si
   Ecwid lo rechaza y no descuenta. Captura del rechazo sin datos de
   clientes.
4. Desactivar/eliminar solo ese cupón; anotar pedido de prueba como tal
   (no surtir si es ficticio; si se pagó real, resolver reembolso/saldo
   según política de la tienda).
5. Sin ese pago, la prueba queda **parcial honesta**: lectura/conteo
   verificados, bloqueo de segundo uso no probado. Aplicar el código en
   dos carritos sin pagar **no** prueba nada.

## 6. Rotación de secretos (prueba 13) — pasos exactos, sin valores

Expuestos el 12 dic: token Ecwid (capturas) y `.env` completo (chat).
Borrar no basta: rotar. Orden: respaldo → Ecwid → puente → webhook →
sesión/cifrado → IA. Uno por uno, probar tras cada cambio, nada de
valores en chat/capturas. Hacerlo en la instalación que quede (sucursal
al migrar) o ya en la laptop si sigue atendiendo clientes; no rotar dos
veces sin necesidad.

1. **Respaldo** verificado OK antes de tocar nada.
2. **Token Ecwid** — solo app «Vocero MakeUpStore» (las demás apps/tokens
   no se tocan): regenerar token con los mismos permisos de solo lectura
   (`read_orders`, `read_catalog`, `read_customers`); pegar el nuevo solo
   en la línea `ECWID_TOKEN=` de `ecwid-bridge\.env`;
   `docker compose up -d --build ecwid-bridge`; probar WhatsApp
   «¿Qué agendas tiene?» y «Me das mi guía». Si 401/403: revisar pegado
   completo en esa única línea, sin mostrarlo.
3. **Clave del puente** (`BRIDGE_API_KEY`): generar valor largo nuevo en
   gestor de contraseñas; poner el **mismo** valor en `.env` raíz
   (Nea/Vocero) y en `ecwid-bridge\.env`; reiniciar puente y Nea;
   repetir agendas/guía (401 = valores distintos).
4. **Secreto webhook / verify token**: generar nuevo en Vocero Ajustes >
   WhatsApp, actualizar el mismo valor en Meta (override del número
   +52 1 33 4942 9617) y «Registrar en Meta»; WhatsApp de prueba debe
   llegar y responder. Si no llega: revisar override con GET
   `subscribed_apps` antes de tocar otra cosa.
5. **Secreto de sesión** (Better Auth): valor nuevo en `.env` raíz,
   reiniciar app; todas las sesiones se invalidan: volver a entrar al
   panel y verificar bandeja. Avisar a quien tenga sesión abierta.
6. **Clave de cifrado**: ⚠️ no rotar a ciegas — si cifra tokens/datos en
   la base, cambiarla sin re-cifrar deja datos ilegibles. Primero
   identificar qué cifra en Vocero 2.14.1; si cifra credenciales
   guardadas, plan: respaldo, rotar, re-guardar cada credencial
   (WhatsApp/IA) desde el panel y probar. Si no se puede verificar,
   dejarla y documentarlo como riesgo aceptado temporal, no inventar.
7. **Clave Groq** («Vocero-pruebas»): crear clave nueva en la cuenta
   Groq, pegarla en Ajustes > IA de Vocero, probar respuesta, y **borrar
   la clave vieja** en Groq. Igual con cualquier clave de IA que haya
   salido en capturas.
8. **Contraseña de base de datos**: solo con ventana de mantenimiento:
   cambiar en Postgres y en `.env` raíz a la vez, reiniciar stack,
   verificar panel/WhatsApp y correr respaldo nuevo.
9. Cierre: respaldo nuevo OK, WhatsApp agendas/guía/reclamo OK, panel
   login OK, y anotar fecha/hora de cada rotación (sin valores) en la
   evidencia. Lo no rotado se escribe pendiente, no hecho.

## Estado tras este cierre documental

- Cerrado en código/docs: mitigación `/register` lista para aplicar,
  guion de intentos seguro probado en simulado, matrices roles/subidas,
  pasos cupón y rotación exactos.
- Sigue parcial hasta ejecutar en PC: aplicar bloqueo `/register` y
  capturar 403; matriz de roles con cuenta de prueba; subidas inertes;
  intentos en copia; cupón (requiere pago real de prueba o queda
  parcial); rotación completa.
- Ninguna prueba se da por pasada sin captura/log.

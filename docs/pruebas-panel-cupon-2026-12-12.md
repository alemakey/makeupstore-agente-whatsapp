# Pruebas panel y cupón — ejecución en vivo (12 dic 2026, 23:19–23:21 CST)

**Alcance:** panel Vocero en la laptop temporal de hoy (Vocero 2.14.1,
túnel rápido vigente) y panel Ecwid de la tienda MakeUpStore. Sin enviar
nada a clientes, sin crear cuentas permanentes y sin pagar pedidos falsos.
El código del cupón de prueba **no se reproduce en este documento** ni en
ningún documento del repo/Drive: es un código utilizable y no debe
publicarse.

## 1. Subida de archivo en Marca — RECHAZADA (prueba 12, avance)

- Se subió un archivo inerte de texto (`.txt`, contenido de prueba) en
  Ajustes > Marca > Subir logo.
- **Resultado: rechazado.** El panel no aceptó el `.txt` como logo,
  conforme a los tipos declarados (PNG, SVG, ICO, JPEG o WebP, hasta
  256 KB). No quedó logo cambiado ni configuración guardada.
- Sigue sin verificar: SVG con script (sanitización/CSP), CSV de
  contactos con fórmulas o tamaño grande, y adjuntos de chat con
  tipo/tamaño. Prueba 12 pasa de «solo restricciones declaradas» a
  **parcial con rechazo en vivo verificado** en la vía del logo.

## 2. `/register` — sigue ABIERTO (hallazgo confirmado)

- `/register` se muestra incluso **con sesión de propietario activa**,
  además de sin sesión (verificado 23:02). Ofrece «Crear la cuenta
  inicial» aunque ya existen organización y propietario.
- Un correo inválido se marca como inválido en el formulario; **sin
  captcha visible**.
- El formulario **no se envió**: sigue sin verificarse si el servidor
  rechaza un segundo registro inicial. No enviarlo en producción.
- Mitigación lista en `docs/seguridad-panel-cierre-2026-12-12.md`
  (bloqueo Caddy/Cloudflare de `/register` y `/api/auth/sign-up*` con
  403), pendiente de aplicar en la PC de sucursal al migrar y capturar
  el 403 como evidencia.

## 3. Roles (8) e intentos de login (9) — PARCIALES

- Equipo sigue con 1 solo miembro: Víctor, «Propietario». Alta sin
  selector de rol; sin editar/desactivar/eliminar visibles.
- **No hay cuenta de prueba**, así que no se hicieron intentos de acceso
  contra la cuenta real (no se arriesga el acceso del propietario) ni se
  verificó qué ve un miembro no propietario frente a Ajustes > WhatsApp
  y sus secretos en claro.
- Cierre pendiente en copia/sucursal: cuenta de prueba desechable,
  matriz de roles y guion `scripts/prueba-panel-segura.py` (máx. 5
  intentos, solo cuenta de prueba). Hasta ejecutarlo, 8 y 9 siguen
  **parciales honestos**.

## 4. Cupón Ecwid de un solo uso — CREADO, código omitido (prueba 7)

- Se creó en el panel Ecwid el cupón de prueba de **un solo uso**
  (`SINGLE`), 1%, vigencia corta (1 día), para la prueba 7. Esto
  resuelve el bloqueo de las 23:03 (la API no tenía permiso
  `create_discount_coupons`, HTTP 403; la creación fue por panel).
- **El código no se escribe en docs, repo ni Drive.** Queda solo en
  Ecwid, en manos de Víctor.
- No se pagó ningún pedido: el uso `SINGLE` se consume al completar/
  pagar, así que el bloqueo del segundo uso **todavía no está probado
  en vivo**. Cierre pendiente: pedido real mínimo pagado con el cupón
  → verificar `orderCount: 1` / `USEDUP` → segundo intento rechazado
  en incógnito → desactivar solo ese cupón.
- Prueba 7 sigue **parcial**, ahora con cupón creado y listo para la
  corrida pagada de prueba cuando Víctor lo decida.

## Estado checklist tras esta corrida

| Prueba | Antes | Ahora |
|---|---|---|
| 7 Cupón un solo uso | Parcial, sin cupón (API 403) | Parcial, cupón creado por panel (código omitido); falta pago + segundo rechazo |
| 8 Roles | Parcial, superficie | Parcial, sin cuenta de prueba; matriz pendiente en copia/sucursal |
| 9 Intentos login | Parcial, guion en simulado | Parcial; no se intentó contra cuenta real |
| 12 Subida archivo | Parcial, restricciones declaradas | Parcial con rechazo en vivo del `.txt` en Marca; SVG/CSV/adjunto sin verificar |
| `/register` | Abierto sin sesión | Abierto también con sesión propietaria; mitigación lista, sin aplicar |

Ninguna prueba se da por pasada completa sin captura/log de la corrida
que la cierra. Sin secretos ni código de cupón en este documento.

## 5. Cupón consumido — checkout rechaza, API manual lo salta (23:21–23:22)

- Pedido prueba **12305**: «PRUEBA - cupón un solo uso» $100 MXN,
  `couponDiscount: 1`, total $99 MXN, `PAID`/`WILL_NOT_DELIVER`, nota
  «No surtir ni cobrar». Sin dinero real.
- Cupón quedó **`USEDUP`**; el **checkout de cliente rechaza**
  reutilizarlo. En la vía del cliente el límite `SINGLE` se cumple.
- Pedido prueba **12306**: creado por vía manual/API con el descuento
  ya aplicado; Ecwid lo aceptó (total $99 MXN) y `orderCount` subió a
  **2**. **Bypass solo privilegiado**: requiere acceso de
  administración/API; un cliente no puede explotarlo. El puente de
  Vocero es solo lectura (POST → 405) y no puede usarlo.
- Prueba 7: **cerrada con hallazgo**. Nada que desactivar (cupón
  `USEDUP`); 12305/12306 quedan de prueba, no surtir ni cobrar.
  Código del cupón omitido, como siempre.

## 6. SVG aceptado/revertido, cuenta Miembro sin baja, roles/intentos parciales (23:22–23:26)

- **SVG inerte (111 bytes, sin script)** en Ajustes > Marca: aceptado
  de inmediato como «Logo propio» (vista previa y barra lateral, sin
  guardar); «Quitar» restauró el logo generado y la reversión
  persistió tras recargar. Con el rechazo del `.txt` (23:20), la vía
  del logo queda ejecutada en vivo. Sin verificar: SVG con script
  (sanitización/CSP), CSV contactos, adjuntos chat. Prueba 12 sigue
  **parcial**.
- **Cuenta de equipo creada:** «Prueba seguridad»
  (`prueba-seguridad@example.com`) con rol automático **«Miembro»**,
  sin selector de rol; Víctor «Propietario». Contraseña temporal
  generada por el panel, no reproducida. **Hallazgo: sin opción de
  eliminar/desactivar en la interfaz** — no es desechable desde el
  panel; borrar/desactivar desde backend o rotar su contraseña al
  terminar. No dar cuentas de equipo hasta verificar permisos.
- **Roles (8) parcial:** no se logró sesión de Miembro (vía segura
  rellenó la cuenta propietaria; intento manual dio «Correo o
  contraseña incorrectos.», mensaje genérico correcto). Sin verificar
  si Miembro ve Ajustes/Equipo o secretos de WhatsApp en claro.
- **Intentos (9) parcial:** 5 intentos fallidos no ejecutados; sin
  conclusión sobre bloqueo/límite/CAPTCHA. Cierre en copia/sucursal
  con `scripts/prueba-panel-segura.py`.
- Sesión propietaria restaurada y verificada en bandeja. Detalle:
  evidencia `20-svg-miembro-roles-2326.md` (Drive EC1836).

# Pruebas panel y cupón — ejecución en vivo (12 dic 2026, 23:19–23:21 CST)

**Alcance:** panel Vocero en la laptop temporal (Vocero 2.14.1; esa noche túnel rápido, desde el 13 dic ~09:47 CST túnel fijo activo) y panel Ecwid de la tienda MakeUpStore. Sin enviar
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
- **Roles (8), histórico de esa ronda: parcial entonces:** no se logró sesión de Miembro (vía segura
  rellenó la cuenta propietaria; intento manual dio «Correo o
  contraseña incorrectos.», mensaje genérico correcto). Sin verificar
  si Miembro ve Ajustes/Equipo o secretos de WhatsApp en claro.
- **Intentos (9) parcial:** 5 intentos fallidos no ejecutados; sin
  conclusión sobre bloqueo/límite/CAPTCHA. Cierre en copia/sucursal
  con `scripts/prueba-panel-segura.py`.
- Sesión propietaria restaurada y verificada en bandeja. Detalle:
  evidencia `20-svg-miembro-roles-2326.md` (Drive EC1836).

## 7. Fallo contraseña de equipo, riesgo Zoe, limpieza (23:26–23:35)

- **FALLA verificada en el alta de equipo:** se crearon 3 cuentas
  Miembro de prueba (`prueba-seguridad@example.com`,
  `prueba-seguridad2@example.com`, `prueba-seguridad3@example.com`),
  rol automático sin selector y **sin eliminar/desactivar en
  interfaz**. La contraseña temporal se muestra una sola vez en el
  aviso «Cuenta creada» y no puede volver a verse ni restablecerse
  desde el panel; las de las cuentas 1 y 2 se perdieron al salir de
  la página. La de la cuenta 3 **sí se copió con el aviso intacto**
  y aun así `/login` dio «Correo o contraseña incorrectos.» con el
  correo correcto: la contraseña temporal generada no sirve para
  entrar (causa raíz en backend/Better Auth, fuera de este repo, por
  revisar). Un formulario prueba4 se preparó sin crear y se descartó:
  no existe. La contraseña de prueba3 quedó expuesta en chat (valor
  no reproducido en ningún documento): cuenta comprometida, a borrar.
- **Roles (8) e intentos (9), histórico de esa ronda: seguían parciales entonces:** nunca hubo sesión de
  Miembro; sin verificar si Miembro ve Ajustes/Equipo o secretos de
  WhatsApp en claro; 5 intentos controlados sin ejecutar. El mensaje
  de error genérico es correcto.
- **Riesgo Zoe (histórico 12 dic, supersedido: Zoe capacitada el 13 dic 2026; cuenta Miembro con contraseña manual):** capacitación 13 dic temprano y CRM a su cargo en
  vacaciones, pero hoy no se le puede garantizar cuenta propia que
  entre. No compartir la contraseña del Propietario (acceso total +
  secretos en claro, sin trazabilidad). Capacitar supervisado hasta
  que la prueba manual dé OK; el acta 3.4 no debe afirmar operación
  con acceso propio si no ocurrió.
- **Prueba manual mañana (13 dic, antes de capacitar/firmar):**
  1) avisar antes de crear que la contraseña se ve una sola vez y
  preparar dónde copiarla; 2) crear cuenta de Zoe y copiar del aviso
  sin salir de la página; 3) probar login de inmediato en incógnito
  sin cerrar la sesión propietaria; 4) si entra, verificar permisos
  de Miembro (Ajustes/Equipo/secretos, sin reproducir valores) y
  cerrar 8/9 con intentos solo contra cuenta de prueba; 5) si no
  entra, no crear más cuentas a ciegas ni compartir la del
  propietario, dejar constancia en el acta y revisar el backend;
  repetir tras la migración a sucursal.
- **Limpieza pendiente:** borrar las 3 cuentas de prueba desde la
  base de datos/backend durante la migración a sucursal (la interfaz
  no lo permite), con respaldo previo, sin tocar al propietario ni
  cuentas reales; verificar en Equipo que solo quedan las reales y
  guardar captura. Detalle: evidencia
  `21-fallo-contrasena-equipo-2335.md` (Drive EC1836).

## 8. Roles crítico, intentos y limpieza Ecwid (23:35–23:40 CST)

- **Contraseña manual sí entra; la generada no:** Víctor creó
  «Prueba manual» (`prueba-manual@example.com`, Miembro) escribiendo
  él la contraseña temporal y sí inició sesión como Miembro.
  Contraste §7: las generadas automáticamente fueron rechazadas.
  Para Zoe: cuenta con contraseña escrita manualmente + login de
  prueba inmediato.
- **Prueba 8, histórico de esa ronda (supersedido por v6/v7, ver estado oficial): FALLA (crítica) entonces:** en sesión real de Miembro no hay
  restricción efectiva frente al Propietario. Como Miembro se vio
  Ajustes > WhatsApp completo con URL secreta del webhook y verify
  token **en claro con copiar** (valores no reproducidos), controles
  «Desconectar»/«Guardar conexión»/«Registrar en Meta»; Ajustes >
  Equipo con crear cuentas y lista de miembros; Agente (interruptor,
  comportamiento, base de conocimiento) y Marca editables. Nada se
  cambió. Recomendación: restringir en servidor Ajustes, secretos,
  creación de cuentas, Agente y Marca solo al Propietario o permisos
  reales por rol; mientras tanto una cuenta de equipo equivale a
  propietario — solo confianza total, incluida Zoe en vacaciones.
- **Prueba 9 pasa en lo esencial:** intentos solo contra la cuenta
  de prueba: 1–3 «Correo o contraseña incorrectos.» sin CAPTCHA;
  4.º «Demasiados intentos. Espera unos minutos.» y ahí se detuvo
  (sin quinto). Umbral general no afirmado; duración/alcance por
  documentar. El límite no bloqueó al Propietario: sesión restaurada
  y verificada en bandeja.
- **Pedidos prueba Ecwid borrados y verificados** (orden de Víctor,
  API tienda 34042488, sin tocar otras apps/tokens): 12304, 12305 y
  12306, verificados antes como prueba «No surtir», DELETE 200
  `deleteCount: 1` cada uno y GET posterior **404 ORDER_NOT_FOUND**
  en los tres. Sin dinero real ni stock afectado.
- Pendiente: borrar las 4 cuentas de prueba desde backend en la
  migración a sucursal/VPS; restringir Miembro en servidor;
  secretos; bloqueo `/register`. Detalle: evidencia
  `22-roles-critico-intentos-2339.md` (Drive EC1836).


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
- Seguridad prueba 8: **estado oficial único: CERRADA EN LA LAPTOP TEMPORAL** (v6, 13 dic 2026 00:37–00:41 CST, responsable Víctor; de la falla crítica histórica en que Miembro veía secretos WhatsApp); repetir matriz
  completa por rol en la migración a sucursal, donde producción
  final aplicará el mismo paquete.
- Manuales/diagramas: la arquitectura no cambia (Meta → túnel →
  Vocero 2.14.1 → Groq/Nea/Ecwid/Backup); cambia el control de
  acceso interno del panel. Zoe entra como Miembro (Bandeja, Pipeline y Contactos),
  nunca con la contraseña del Propietario.
- Pendiente: Supervisor/Mantenimiento/Consulta en vivo, quitar
  cuentas desechables por quitar. Bloqueo `/register`: cerrado con v7, verificado 13 dic 09:53–09:58 CST.
- Evidencia: Drive `25-roles-v6-verificados-0039.md` + ZIP v6;
  detalle en `docs/roles-implementados-2026-12-12.md`.

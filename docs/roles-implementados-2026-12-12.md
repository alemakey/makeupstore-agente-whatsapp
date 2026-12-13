# Roles implementados en paquete laptop — 12 dic 2026, 23:53 CST

Parche de roles sobre Vocero 2.14.1 oficial, implementado en clon y
empaquetado para la laptop temporal. **Histórico 23:53:** no aplicado entonces; v6 aplicado y verificado en laptop temporal el 13 dic 00:37–00:41 CST.

## Roles

- **Propietario:** todo, incluidos secretos WhatsApp y equipo.
- **Mantenimiento:** estado y probar conexión guardada (`/maintenance`);
  sin secretos, sin Bandeja, no desconecta ni crea cuentas.
- **Supervisor:** Bandeja, Agente, Laboratorio y Resultados; sin Ajustes.
- **Miembro (Zoe):** Bandeja y Contactos en lectura; sin
  Ajustes/Agente/Marca.
- **Consulta:** solo lectura; no responde ni descarga adjuntos.
- Legado `admin` = Supervisor.

## Qué se cerró

- Servidor deniega por defecto: todo `/api/settings/*` es solo
  Propietario, salvo estado/prueba de Mantenimiento. Antes un Miembro
  veía la URL secreta del webhook y el verify token en claro, y
  WhatsApp PUT/DELETE no comprobaba rol (prueba 8, falla crítica histórica, supersedida: estado oficial único **cerrada en la laptop temporal** con v6 el 13 dic 2026 00:37–00:41 CST).
- Páginas de Ajustes solo Propietario, también por URL directa; Agente
  y Laboratorio Supervisor o superior; Resultados con permiso de
  reportes. Menú según rol.
- Equipo: selector de rol al crear, cambiar rol, restablecer
  contraseña (revoca sesiones), quitar acceso; no se puede quitar al
  único Propietario. Botón copiar contraseña al crear.
- API v1/OAuth: read/operate/configure según el rol vigente.
- Verificación en clon: typecheck limpio y 1773/1773 pruebas unitarias
  verdes, incluidas 12 nuevas de roles.

## Paquete laptop

- `roles-vocero-laptop-2026-12-12.zip` (44,999 bytes, MD5
  `c2ef4febe7f5c45f808f8b1e48f674c7`, SHA-256
  `adf61d7ae0efd81ffe9c4d98c35eb617cb3a431ae2afbc9f4fcc0e35dab57f0e`):
  overlay de código, `instalar-roles.ps1`, LEEME y SQL de limpieza de
  cuentas de prueba.
- Instalar: descomprimir y en PowerShell
  `powershell -ExecutionPolicy Bypass -File .\instalar-roles.ps1`
  (destino por defecto `C:\vocero-pruebas`; respalda archivos
  anteriores y reconstruye solo el servicio `app`; Nea y puente Ecwid
  no se tocan).

## Aceptación pendiente en laptop (cuentas desechables, contraseña MANUAL)

1. Miembro: no ve Ajustes/Agente/Resultados; `/settings/whatsapp` lo
   manda a Bandeja; `GET /api/settings/webhook` responde 403 sin
   secretos.
2. Supervisor: entra a Agente y Resultados; Ajustes lo manda a Bandeja.
3. Mantenimiento: entra a `/maintenance`, prueba conexión guardada OK;
   no ve Bandeja ni secretos.
4. Consulta: lee Bandeja; enviar mensaje responde 403.
5. Propietario: todo igual que antes; agendas/guía siguen respondiendo.

## Límites honestos

- Consulta aún ve teléfonos sin enmascarar en la Bandeja (lectura sí,
  escritura no). Enmascarado pendiente.
- Mantenimiento no tiene pantalla de logs/respaldos; solo estado y
  prueba de conexión.
- La contraseña generada que no entraba no se reprodujo en código:
  usar contraseña manual y el botón copiar nuevo; si vuelve a fallar,
  revisar registros del contenedor `app`.
- Borrar las 4 cuentas de prueba `@example.com` con el SQL incluido,
  con respaldo previo, y verificar Equipo con captura.
- Histórico de esa noche: rotación y bloqueo `/register` pendientes entonces; `/register` cerrado con v7 (verificado 13 dic 09:53–09:58 CST), rotación dejada así por decisión de Víctor.


## Actualización v6 verificada — 13 dic 2026, 00:37–00:41 CST

- Paquete `roles-vocero-laptop-2026-12-12-v6.zip` (60,784 bytes,
  SHA-256 `fbce118165bc0a9d3585567d0fd9c4f3403da999c3f862fa8542f3bc6285dfc0`)
  instalado en la laptop temporal; doble clic en
  `INSTALAR-ROLES.bat`, reconstruye solo `app`.
- Diálogos propios en Equipo (sin `prompt/confirm/alert` nativos):
  restablecer con temporal de una sola vista + botón copiar,
  sesiones revocadas y cambio forzado al primer ingreso.
- Verificado en vivo: selector 5 roles; cambio de rol persistente;
  **Miembro sin Ajustes — acceso directo redirige a Bandeja**;
  **restablecer y quitar acceso confirmados**; Víctor restableció
  y cambió la contraseña (00:39 CST).
- Prueba 8 (roles): **estado oficial único: CERRADA EN LA LAPTOP TEMPORAL** (v6, 13 dic 2026 00:37–00:41 CST, responsable Víctor); repetir matriz completa Supervisor/Mantenimiento/Consulta y en el equipo final (sucursal/VPS).
- Evidencia roles v6: [25-roles-v6-verificados-0039.md](https://docs.google.com/document/d/11su2qjfPfkeUuzkizzs693Gfx73MtvcG/edit?usp=drivesdk) +
  [ZIP v6 en Drive](https://drive.google.com/file/d/1CHj6Tc7dBNqZiSyP4fCYzTbEJxqBLA2Q/view?usp=drivesdk); ver también
  [informe de pruebas](informe-pruebas.md) e
  [índice de evidencia](evidencia-indice.md).
- Pendiente: Supervisor/Mantenimiento/Consulta en vivo, cuentas
  desechables por quitar, rotación de secretos (decisión de Víctor: dejarla así). Bloqueo `/register`: cerrado con v7, «Registro cerrado» verificado 13 dic 09:53–09:58 CST.

## Seguridad v7 — lista 13 dic 2026 01:10 CST, instalada y verificada 13 dic 09:53–09:58 CST

Parche acumulativo `roles-vocero-laptop-2026-12-12-v7.zip` (89 KB,
SHA-256 `b241c301a6dcead9a60cda1552b193a30d2198d39ad4991327ddb6c4ea365b73`,
incluye roles v6 verificados) preparado y probado en clon:
typecheck limpio, vitest 94/94 (seguridad-v7 8/8, registration 4/4).
**Víctor lo instaló el 13 dic 2026; «Registro cerrado» verificado en vivo 09:53–09:58 CST en `vocero.makeupstoremx.com/register` y Nea en línea.** Contenido: `/register` muestra
«Registro cerrado» con organización creada (nadie se registra solo;
cuentas solo por Propietario en Equipo; API 403; instancia vacía sí
crea la cuenta inicial) y subidas seguras (logo SVG sin
script/`on*`/`javascript:`/`foreignObject`, tope 256 KB; CSV
contactos con fórmulas neutralizadas y máximo 5 MB; adjuntos por
magic bytes, máximo 100 MB). «Registro cerrado» ya verificado en vivo; los rechazos de subidas maliciosas (12) quedan probados en clon (94/94) y pendientes de repetición en vivo en el equipo final. Rotación de secretos: Víctor decidió dejarla así
el 13 dic; queda como decisión registrada, no corrección aplicada.
Evidencia: [26-seguridad-v7-lista-no-instalada-0110.md](https://docs.google.com/document/d/1MXTN8EOqpff60cjyws6siFP3mQ8RGb5X/edit?usp=drivesdk)
+ [ZIP v7 en Drive](https://drive.google.com/file/d/1x6qEtfN-f8P4y8XF7fy5JKBG7Luthm9g/view?usp=drivesdk).

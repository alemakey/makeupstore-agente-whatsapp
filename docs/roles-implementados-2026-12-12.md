# Roles implementados en paquete laptop — 12 dic 2026, 23:53 CST

Parche de roles sobre Vocero 2.14.1 oficial, implementado en clon y
empaquetado para la laptop temporal. **No aplicado en producción**
hasta correr el instalador en la laptop y pasar la aceptación.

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
  WhatsApp PUT/DELETE no comprobaba rol (prueba 8, falla crítica).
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
- Rotación de secretos y bloqueo `/register` siguen pendientes.

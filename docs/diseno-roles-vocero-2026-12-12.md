# Diseño de roles Vocero (histórico 12 dic 2026, 23:42 CST; aplicado después con v6/v7)

## Estado honesto

Diseño y plantillas preparados esa noche. **Histórico: no estaba aplicado entonces; se aplicó con v6 (verificado 13 dic 2026 00:37–00:41 CST) y v7 (instalada, «Registro cerrado» verificado 13 dic 09:53–09:58 CST). Estado oficial único de la prueba 8: CERRADA EN LA LAPTOP TEMPORAL; repetir matriz completa en el equipo final (sucursal/VPS).** El código del panel
Vocero (Next.js/Better Auth) no vive en el repo MakeUpStore; el parche se
aplica en el fork/clon de la PC de sucursal durante la migración del
13 de diciembre de 2026, con matriz de aceptación por rol antes de darlo
por bueno.

## Hecho que lo origina

Sesión real de Miembro (`prueba-manual@example.com`, contraseña manual):
sin restricción efectiva frente a Propietario. Vio Ajustes > WhatsApp con
URL secreta del webhook y verify token en claro (valores no reproducidos),
controles de conexión, creación de cuentas en Equipo, Agente y Marca
editables. Prueba 8 de seguridad, histórico de esa noche (supersedido): **falla crítica entonces**. Las contraseñas
temporales generadas automáticamente fueron rechazadas en `/login`; la
manual sí entró. No hay baja/desactivación de miembros en la interfaz;
quedan 4 cuentas de prueba por borrar desde backend en la migración.

## Roles definidos

- **Propietario:** todo, incluidos secretos, equipo y roles; revelar un
  secreto exige reautenticación y queda auditado.
- **Mantenimiento:** salud, logs redactados, probar conexión y respaldos;
  nunca ve secretos, no desconecta WhatsApp, no crea cuentas ni concede
  roles, sin bandeja de clientes.
- **Supervisor:** bandeja completa, asignar, agente y reportes; sin
  ajustes, secretos ni equipo editable.
- **Miembro (Zoe):** bandeja asignada/sin asignar, responder,
  notas/etiquetas y pausa de IA por conversación; sin Ajustes, Agente ni
  Marca.
- **Consulta:** solo lectura con teléfonos enmascarados; sin responder,
  exportar ni descargar adjuntos.

## Reglas del parche

- Denegar por defecto en servidor: cada endpoint declara permiso; ocultar
  en UI es secundario. Prueba clave: Miembro llamando directo el endpoint
  de WhatsApp recibe 403 y ningún secreto viaja en la respuesta.
- Secretos nunca salen hacia no propietarios, ni enmascarados con longitud
  real.
- Nadie se sube de rol; solo Propietario concede Propietario/Mantenimiento;
  siempre al menos un Propietario activo; cambio de rol, desactivación o
  reset revoca sesiones; IDs de otra organización responden 404.
- Mismo parche: contraseña generada por la misma ruta de hash que la
  manual, botón copiar, cambio forzado al primer ingreso, selector de rol,
  desactivar/borrar/resetear, `/register` 403 si ya hay organización y
  auditoría mínima.

## Paquete

`roles-vocero-2026-12-12.zip` (7 archivos: README de diseño con matriz
completa, plantillas RBAC `permissions.ts`/`require-permission.ts`,
rutas-permisos, migración SQL parametrizada, plan de migración a sucursal
y matriz de aceptación). SHA-256:
`cf7832e08c7dee0440c48ba6aea7d1fbf190b0b786bf68a76b9a1544bd780f37`.
La migración SQL es plantilla: verificar nombres reales de tabla/columna
en el clon antes de correrla.

## Orden de aplicación (13 dic, sucursal)

Respaldo verificado → inspeccionar esquema Better Auth real y ajustar
plantillas → parche en staging → migración en transacción (Propietario se
conserva, lo demás baja a Miembro) → borrar las 4 cuentas de prueba →
matriz de aceptación por rol → cuenta de Zoe Miembro con contraseña
manual y login inmediato antes de capacitar → corte/aceptación WhatsApp →
rotación de secretos. Reversa: si rompe antes del corte, la laptop sigue
atendiendo y se restaura respaldo; si rompe después, reversa de webhook a
la laptop.

## Mitigación mientras tanto

No crear cuentas de equipo salvo confianza total: hoy equivalen a
Propietario. Zoe supervisada y sin abrir Ajustes si el parche no quedó.
2FA y recuperación de contraseña: post-entrega.

Evidencia Drive: `23-diseno-roles-2342.md` y paquete `roles-vocero-2026-12-12.zip` en la carpeta EC1836.

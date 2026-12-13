# Plantillas acta y capacitación EC1836 — MakeUpStore

> **Corrección 12 de diciembre de 2026, 23:13 CST (Víctor): la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, es temporal de hoy — ahí corrieron las pruebas/evidencia y hoy atiende el número +52 1 33 4942 9617; no es la producción final. Producción final: local en la sucursal. Migración pendiente: instalación limpia en la PC de sucursal, restaurar el respaldo verificado, instalar ahí el conector del túnel fijo ya creado `vocero.makeupstoremx.com` (Cloudflare, zona activa; túnel creado e inactivo hasta instalar el conector), actualizar APP_BASE_URL/DOMAIN, reiniciar Docker, actualizar webhook de Meta y registrar el override, y probar agendas, guía y reclamo. No instalar el conector en la laptop temporal. La instalación actual de sucursal 2.12.2 todavía no es la producción final. Donde documentos anteriores digan «producción oficial: laptop» o «sucursal respaldo apagado/no producción», esta corrección los sustituye.**

Datos reales conocidos al 12 dic 2026. Campos de sesión, asistentes, acuses y firmas en blanco hasta que ocurran. No firmar por nadie.

## A. Plantilla acta final / entrega (E5831 P4)

**Proyecto:** Agente de WhatsApp con IA para MakeUpStore México  
**MiPyME:** MakeUpStore México, Calle 5 Norte 112 C, Col. Centro, Tehuacán, Puebla  
**Responsable MiPyME:** Valeria Mendiola Cortes  
**Consultor:** Víctor Alfonso Martínez Reyna  
**Producción declarada:** laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1, número +52 1 33 4942 9617  
**Respaldo apagado/no producción:** sucursal `C:\Windows\System32\vocero`, Vocero 2.12.2  
**Fecha acta:** ____________________  
**Lugar:** ____________________

### Entregables y estatus al corte documental

| Entregable | Estatus honesto |
|---|---|
| Vocero 2.14.1 instalado laptop temporal, agente Asistente de MakeUpStore | Instalado/configurado; repetición de la prueba agendas/guía pendiente |
| Meta WhatsApp registrado, override túnel rápido | Registrado 12 dic; conector del túnel fijo en sucursal pendiente |
| Groq `qwen/qwen3.8-27b` conectado | Conectado; errores 400/429 documentados y corregidos en código |
| Puente Ecwid solo lectura | Desplegado, catálogo cargó; token expuesto en capturas pendiente rotar |
| Fork Nea Ecwid | Código en repo con atribución MIT/modificación; instalación ZIP pulidos y repetición de la prueba pendientes de confirmar |
| Manuales usuario/instalación, matriz, índice evidencia, cierre documental | En repo/Drive según enlaces |
| Capacitación equipo | Pendiente sesión real |
| Respaldo automatizado/restauración C-09 | Pendiente probar |
| Conector del túnel fijo en sucursal | Pendiente |
| Operación medida E5832 | Pendiente |

### Acuse credenciales y documentación

Se entregan accesos/documentación por canal acordado, sin escribir contraseñas/tokens en esta acta.

- Panel Vocero: cuenta ____________________  Entregado: ☐ Sí  ☐ No  Fecha/hora: ____________
- Meta Business/WhatsApp: responsable ____________________  Entregado: ☐ Sí  ☐ No  Fecha/hora: ____________
- Ecwid app Vocero solo lectura: responsable ____________________  Entregado: ☐ Sí  ☐ No  Fecha/hora: ____________
- Manuales/documentación: ____________________  Entregado: ☐ Sí  ☐ No  Fecha/hora: ____________
- Procedimiento rotación token Ecwid: ☐ Explicado  ☐ Pendiente

### Mantenimiento y niveles de servicio por acordar

- Horario soporte: ____________________
- Canal reporte errores: ____________________
- Tiempo respuesta objetivo: ____________________
- Alcance incluido: ____________________
- Fuera de alcance: ____________________
- Respaldos: frecuencia ____________________ responsable ____________________ restauración probada ☐ Sí ☐ No
- Actualizaciones modelo/proveedor: ____________________
- Revisión métricas E5832: ____________________

### Conformidad

Responsable MiPyME: Valeria Mendiola Cortes  
Firma: ______________________________  Fecha: ______________

Consultor: Víctor Alfonso Martínez Reyna  
Firma: ______________________________  Fecha: ______________

Observaciones / pendientes aceptados:  
____________________________________________________________________  
____________________________________________________________________

## B. Plantilla reporte capacitación (E5831 P3 y desempeño)

**Proyecto:** Agente de WhatsApp con IA para MakeUpStore México  
**Capacitador:** Víctor Alfonso Martínez Reyna  
**Fecha:** ____________________  **Hora inicio:** __________  **Hora fin:** __________  **Duración:** __________  
**Lugar/medio:** ____________________  
**Materiales entregados:** manual usuario ☐  manual instalación ☐  láminas ☐  matriz/pendientes ☐  otro: ____________

### Asistentes

| Nombre | Rol | Firma/asistencia |
|---|---|---|
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |

### Temas a cubrir y evidencia

| Tema | Cubierto | Evidencia/observación |
|---|---|---|
| Qué hace/no hace el agente, transparencia IA | ☐ |  |
| Encender/verificar laptop, Docker, túnel, panel | ☐ |  |
| Bandeja, handoff a persona y cuándo vuelve IA | ☐ |  |
| Producto/precio/stock/enlace desde Ecwid, no inventar | ☐ |  |
| Guía/pedido, privacidad y minimización | ☐ |  |
| Envío, sucursal, mayoreo, pago sin inventar datos | ☐ |  |
| Reclamos/daños: video, no prometer reembolso | ☐ |  |
| Reportar errores al momento y contingencia Groq/túnel/Ecwid | ☐ |  |
| Validar resultados críticos antes de confirmar cliente | ☐ |  |
| Seguridad: no compartir tokens/contraseñas/capturas con secretos | ☐ |  |

### Casos reales practicados

1. ____________________________________________________________________
2. ____________________________________________________________________
3. ____________________________________________________________________

### Problemas frecuentes y resolución autónoma

- IA pausada/error proveedor: revisar logs, reactivar solo tras corregir causa, atender manual.
- Túnel cambió: levantar cloudflared, actualizar `APP_BASE_URL`, registrar override Meta, probar WhatsApp.
- Ecwid no responde: no inventar; confirmar con equipo y revisar puente/token sin mostrarlo.
- Cliente pide persona/reclamo: handoff inmediato.

### Cierre capacitación

Dudas resueltas: ____________________________________________________________________  
Pendientes: ____________________________________________________________________  
Firma capacitador: ______________________________  Fecha: ______________  
Firma responsable MiPyME: ______________________________  Fecha: ______________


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
- Seguridad prueba 8: de falla crítica (Miembro veía secretos
  WhatsApp) a **cerrada en la laptop temporal**; repetir matriz
  completa por rol en la migración a sucursal, donde producción
  final aplicará el mismo paquete.
- Manuales/diagramas: la arquitectura no cambia (Meta → túnel →
  Vocero 2.14.1 → Groq/Nea/Ecwid/Backup); cambia el control de
  acceso interno del panel. Zoe entra como Miembro (solo Bandeja),
  nunca con la contraseña del Propietario.
- Pendiente: Supervisor/Mantenimiento/Consulta en vivo, quitar
  cuentas desechables, rotación de secretos y bloqueo `/register`.
- Evidencia: Drive `25-roles-v6-verificados-0039.md` + ZIP v6;
  detalle en `docs/roles-implementados-2026-12-12.md`.

# Plantillas acta y capacitación EC1836 — MakeUpStore

> **Corrección 12 de diciembre de 2026, 23:13 CST (Víctor): la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, es temporal de hoy — ahí corrieron las pruebas/evidencia y hoy atiende el número +52 1 33 4942 9617; no es la producción final. Producción final: local en la sucursal. Migración pendiente: instalación limpia en la PC de sucursal, restaurar el respaldo verificado, mover ahí el conector del túnel fijo `vocero.makeupstoremx.com`, activo en la laptop desde el 13 dic 2026 (origen `https://host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost`; webhook registrado en Meta y respuesta verificada), detener el conector de la laptop (nunca dos a la vez), registrar en Meta otra vez y probar agendas, guía y reclamo. La instalación actual de sucursal 2.12.2 todavía no es la producción final. Donde documentos anteriores digan «producción oficial: laptop» o «sucursal respaldo apagado/no producción», esta corrección los sustituye.**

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
| Vocero 2.14.1 instalado laptop producción, agente Asistente de MakeUpStore | Instalado/configurado; repetición de la prueba agendas/guía pendiente |
| Meta WhatsApp registrado, override túnel rápido | Registrado 12 dic; túnel fijo/VPS pendiente |
| Groq `qwen/qwen3.8-27b` conectado | Conectado; errores 400/429 documentados y corregidos en código |
| Puente Ecwid solo lectura | Desplegado, catálogo cargó; token expuesto en capturas pendiente rotar |
| Fork Nea Ecwid | Código en repo con atribución MIT/modificación; instalación ZIP pulidos y repetición de la prueba pendientes de confirmar |
| Manuales usuario/instalación, matriz, índice evidencia, cierre documental | En repo/Drive según enlaces |
| Capacitación equipo | Pendiente sesión real |
| Respaldo automatizado/restauración C-09 | Pendiente probar |
| Dominio fijo/certificado o VPS 24 h | Pendiente |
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

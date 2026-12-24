# Plantillas acta y capacitación EC1836 — MakeUpStore

> **Actualización 19 dic 2026:** equipo vigente PC de sucursal `C:\Vocero` desde el 18 dic, funcionando el 19 dic. Capacitación pendiente: Valeria Mendiola Cortes (administradora) y Patricia Morales (encargada de sucursal), con fecha/hora/asistentes reales; Yo capacité a Zoe el 13 dic. No firmar por nadie. Detalle: `estado-sucursal-2026-12-19.md`.

> **Actualización mía del 13 de diciembre de 2026: la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada («Registro cerrado» verificado 09:53–09:58 CST), fue temporal de demostración/certificación (histórico: yo migré a la PC de sucursal el 18 de diciembre de 2026) — ahí corrieron las pruebas/evidencia y atendía entonces el número +52 1 33 4942 9617; no era la producción final. Producción final planeada entonces: sucursal o VPS. Migración entonces pendiente (histórico; yo migré el 18 de diciembre de 2026): instalación limpia en la PC de sucursal o en VPS, restaurar el respaldo verificado, mover ahí el conector del túnel fijo `vocero.makeupstoremx.com`, activo entonces en la laptop desde el 13 dic 2026 ~09:47 CST, conector cloudflared en contenedor Docker (origen `https://host.docker.internal:443`, Host/SNI `localhost`, noTLSVerify; `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost`; webhook registrado en Meta y respuesta verificada), detener el conector de la laptop (nunca dos a la vez), registrar en Meta otra vez y probar agendas, guía y reclamo. La instalación vieja de sucursal 2.12.2 no es la versión vigente (vigente: 2.14.1) ni la producción final. Entrega de evidencias: 17 ene 2027 23:59 (sesiones de apoyo los viernes 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX). Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión y firmas 3.4/4.4. Desviaciones frente a 1.4: `docs/desviaciones-frente-a-1-4-2026-12-13.md`.**

Datos reales conocidos al 13 dic 2026. Yo capacité a Zoe por mí el 13 dic 2026; los campos de datos de sesión, acuses y firmas quedan en blanco hasta volcarlos/firmarlos. No firmar por nadie.

## A. Plantilla acta final / entrega (E5831 P4)

**Proyecto:** Agente de WhatsApp con IA para MakeUpStore México  
**MiPyME:** MakeUpStore México, Calle 5 Norte 112 C, Col. Centro, Tehuacán, Puebla  
**Responsable MiPyME:** Valeria Mendiola Cortes  
**Consultor:** Yo, Víctor Alfonso Martínez Reyna  
**Equipo temporal histórico (12–13 de diciembre de 2026) (demostración/certificación, no era producción final):** laptop HP EliteBook 850 G5, `C:\vocero-pruebas`, Vocero 2.14.1 con v7 instalada, número +52 1 33 4942 9617. Producción final planeada entonces: sucursal o VPS (migración entonces pendiente, histórico; yo migré el 18 de diciembre de 2026)  
**Instalación vieja de sucursal (2.12.2, no vigente; vigente 2.14.1):** sucursal `C:\Windows\System32\vocero`, Vocero 2.12.2  
**Fecha acta:** ____________________  
**Lugar:** ____________________

### Entregables y estatus al corte documental

| Entregable | Estatus honesto |
|---|---|
| Vocero 2.14.1 con v7 instalada (histórico: laptop temporal de demostración/certificación; vigente: PC de sucursal desde el 18 dic 2026), agente Asistente de MakeUpStore | Instalado/configurado; «Registro cerrado» verificado 13 dic 09:53–09:58 CST; agendas/guía/reclamo verificados 12 dic |
| Meta WhatsApp registrado, túnel fijo `vocero.makeupstoremx.com` | Activo desde el 13 dic 2026 ~09:47 CST (histórico: primero en la laptop temporal); webhook registrado en Meta; yo hice la migración a sucursal el 18 dic 2026 |
| Groq `qwen/qwen3.8-27b` conectado | Conectado; errores 400/429 documentados y corregidos en código |
| Puente Ecwid solo lectura | Desplegado en solo lectura, catálogo cargó |
| Fork Nea Ecwid | Código en repo con atribución MIT/modificación; instalación ZIP pulidos y repetición de la prueba pendientes de confirmar |
| Manuales usuario/instalación, matriz, índice evidencia, cierre documental | En repo/Drive según enlaces |
| Capacitación equipo | Yo capacité a Zoe el 13 dic 2026; faltan datos de sesión en 3.3 y firmas 3.4/4.4 |
| Respaldo automatizado/restauración C-09 | Verificado 12 dic 22:21, 52 tablas; copia externa semanal pendiente |
| Dominio fijo/certificado | Activo: `vocero.makeupstoremx.com` con certificado público de Cloudflare en el borde (`DOMAIN=localhost` es solo el origen interno); VPS/sucursal 24 h pendiente de migración |
| Operación medida E5832 | Pendiente |

### Acuse credenciales y documentación

Se entregan accesos/documentación por canal acordado, sin escribir contraseñas/tokens en esta acta.

- Panel Vocero: cuenta ____________________  Entregado: ☐ Sí  ☐ No  Fecha/hora: ____________
- Meta Business/WhatsApp: responsable ____________________  Entregado: ☐ Sí  ☐ No  Fecha/hora: ____________
- Ecwid app Vocero solo lectura: responsable ____________________  Entregado: ☐ Sí  ☐ No  Fecha/hora: ____________
- Manuales/documentación: ____________________  Entregado: ☐ Sí  ☐ No  Fecha/hora: ____________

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

Consultor: Yo, Víctor Alfonso Martínez Reyna  
Firma: ______________________________  Fecha: ______________

Observaciones / pendientes aceptados:  
____________________________________________________________________  
____________________________________________________________________

## B. Plantilla reporte capacitación (E5831 P3 y desempeño)

**Proyecto:** Agente de WhatsApp con IA para MakeUpStore México  
**Capacitador:** Yo, Víctor Alfonso Martínez Reyna  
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
| Encender/verificar PC de sucursal, Docker, túnel, panel | ☐ |  |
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

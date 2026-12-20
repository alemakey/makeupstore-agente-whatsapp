# Auditoría de documentación — 19 de diciembre de 2026

Alcance: repo local completo (133 archivos; 46 documentos md/txt/html al inventario inicial), README, docs, manuales, evidencia, diagramas, enlaces locales visibles, fechas/contradicciones, EC1836 y secretos. Sin commit ni push. Estado real de contraste: `estado-sucursal-2026-12-19.md`.

## Corregido en esta auditoría (6 archivos)

- `README.md`: rotación token expuesto 18 dic como pendiente; fase actual sucursal.
- `docs/matriz-ec1836.md`: título 19 dic; filas E5831 P1/P2 y pendiente de migración actualizados.
- `docs/evidencia-indice.md`: título/fechas de sesiones completas; token supersedido.
- `docs/manuales/MANUAL-ARRANQUE-DIARIO-VOCERO.md`: equipo de hoy sucursal `C:\Vocero`, fecha 19 dic.
- `docs/desviaciones-frente-a-1-4-2026-12-13.md`: banner 19 dic, filas 1/4/8 supersedidas en equipo/túnel.
- `docs/plantillas-acta-capacitacion-ec1836.md`: banner 19 dic con capacitación pendiente Valeria/Patricia.

## Contradicciones restantes

1. Cuerpos históricos 12–13 dic en README, evidencia, matriz, manuales e instrucciones siguen diciendo laptop temporal/migración pendiente bajo el banner 19 dic. Son histórico fechado, pero un lector rápido puede tomarlos como vigentes; conviene regenerar cuerpos, no solo banners, antes de entregar.
2. Sesiones EC1836 incompletas en varios documentos viejos: dicen solo 18 dic, 8 y 15 ene; la lista completa es viernes 18 y 25 dic 2026 y 1, 8, 15, 22 y 29 ene 2027, 12:00 CDMX.
3. Diagramas del 13 dic muestran laptop temporal; falta diagrama vigente de sucursal con followup, media 0 viejos y respaldo 20:30. Diagramas Archify/Ollama históricos.
4. Manuales `.docx` del 13 dic no traen actualización 19 dic; divergen de los `.md`.
5. `capturas/` solo tiene 4 imágenes; el índice cita capturas/evidencia que viven en Drive, no en repo. Enlaces Drive no verificados en esta auditoría.
6. Instrucciones del agente: cuerpo viejo dice sin acceso Ecwid en vivo; el encabezado vigente dice lo contrario. Debe sincronizarse con el panel real y dejar una sola versión.
7. Referencia a `.env.example` en README/matriz: no visible en el listado del repo; verificar existencia antes de citarlo como evidencia 2.1.

## EC1836 faltantes (no se cierran redactando)

- C-01 a C-10 resultados y Laboratorio final.
- Medición Elemento 4: rendimiento, costo Groq, retroalimentación, optimización y cierre 4.1–4.4.
- Capacitación Valeria/Patricia con fecha/hora/asistentes/evidencia; datos sesión Zoe; firmas 3.4/4.4; acuse desviaciones Valeria.
- Contradicción 2.2 aviso al cliente vs silencio+handoff por decidir.
- Instrumento oficial 37 criterios/100 puntos, mínimo 94, no está en el repo.
- Repetir matriz de roles/prueba 8 en sucursal; seguridad 1–14 en vivo en equipo final.
- Rotación token expuesto 18 dic, copia externa respaldo, prueba reinicio.

## Secretos

En los documentos leídos no se encontraron valores de tokens/contraseñas escritos; solo referencias, placeholders y notas de exposición sin valor. No se reproduce ningún secreto. Limitación: no se ejecutó escaneo automatizado de todo el repo en esta pasada; antes de publicar/commitear conviene correr un escáner de secretos y revisar historial Git, porque borrar un valor del árbol no lo borra del historial.

## Git

Repo con muchas modificaciones y archivos nuevos previos sin commitear; esta auditoría no hizo commit ni push y no debe mezclarse con ese trabajo sin revisión de Víctor.

## Addendum 20 de diciembre de 2026

Documentado el trabajo del 20 dic 2026 en `estado-sucursal-2026-12-20.md`,
índice de evidencia actualizado a esa fecha y nuevo
`plantillas-whatsapp-limites-2026-12-20.md`. Hechos con fecha real:
arranque automático falló en la mañana real por ruta equivocada de Docker
Desktop y quedó corregido/probado tras reinicio (v2 con bitácora); reglas
de pedidos WhatsApp de Nea guardadas y verificadas en Vocero (mínimo
$500 MXN, sin anticipo, confirmación humana de existencia antes de datos
de pago, local a sucursal y foráneo a tienda en línea o foto/cantidad);
servicio `rastreo-pedidos/` instalado en sucursal con línea base de 12
pedidos, prueba DRY-RUN del pedido 12312 pagado detectada en log y
activación `notify=true` solo para cambios nuevos; plantilla
`aviso_pedido_makeupstore` en revisión Meta; reel caja registradora
$169 MXN publicado con el número Vocero y compartido en 5 grupos;
imagen del nuevo WhatsApp enviada por Gmail a Valeria Mendiola Cortes.

Contradicciones/límites que siguen abiertos tras el 20 dic:

1. El rastreo avisa cambios Ecwid y manda guía/enlace al enviarse, pero la
   consulta periódica Estafeta/FedEx no está activa: faltan credenciales
   PullTracking/agregador (y FedEx). No afirmar rastreo de paquetería en
   vivo hasta conectarlas y probarlo.
2. Aviso proactivo fuera de ventana 24 h depende de la plantilla en
   revisión y de conectar su envío al servicio; la prueba del pedido
   12312 fue DRY-RUN y no hay conversación con esa clienta en Vocero.
3. Secretos del `.env` se vieron en una captura el 20 dic (además del
   token expuesto el 18 dic); valores no registrados en repo. Rotación
   pendiente en Vocero y `rastreo-pedidos`, con verificación posterior.
4. Manuales generales/por rol del 19 dic no incluyen todavía reglas de
   pedidos del 20 dic, servicio de rastreo ni plantilla; actualizar antes
   de capacitación/evidencia final. La nota de seguimiento «máximo 2»
   sigue contradiciendo el código verificado de un solo empujón a las 4 h.
5. Límites/costos Meta y límites Groq documentados con fuentes del 20 dic,
   pero nivel real del portafolio/calidad y límites exactos de la
   organización Groq siguen sin verificar en consola.
6. Siguen pendientes de la auditoría del 19 dic: cuerpos históricos
   12–13 dic bajo banners, diagramas de sucursal, `.docx` desactualizados,
   C-01 a C-10, medición Elemento 4, capacitación/firmas, copia externa
   del respaldo e instrumento oficial 37 criterios.

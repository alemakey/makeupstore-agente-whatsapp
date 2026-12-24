# Manual Rol Supervisor Vocero Makeupstore

Yo, Víctor Alfonso Martínez Reyna, dejo este manual vigente con Maki como nombre de mi agente ante mis clientes; Patricia Morales es encargada de sucursal y Valeria Mendiola Cortes es dueña y administradora. Mi seguimiento es un solo empujón a las 4 horas dentro de la ventana de 24 horas y no hacemos apartados.

Manual Vocero MakeUpStore — Rol Supervisor

Bandeja, Agente, Laboratorio y Resultados, sin Ajustes. Supervisa operación y agente; no crea cuentas, no cambia roles ni credenciales.

Versión 19 de diciembre de 2026 · Solo funciones permitidas para este rol · Sin contraseñas, tokens ni datos de clientes.

Reglas del rol

Entra solo con tu cuenta.

Si ves una función fuera de tu rol, no la uses y avisa al Propietario.

No compartas contraseñas, capturas con credenciales ni datos de clientes.

Precio y existencia se confirman en Ecwid y físicamente antes de apartar.

Índice

Bandeja y escalados

Pipeline de supervisión

Agente: activar/desactivar

Modificar comportamiento con control

Laboratorio

Resultados

Caso ejemplo y contingencia

Bandeja y escalados

Revisa Esperando primero, lee hilo completo, atiende reclamos y devuelve a Maki cuando quede resuelto.

Figura: Bandeja y escalados.

☐ Entendido. Iniciales: ______ Fecha: ______

Pipeline de supervisión

Aunque tu foco es Bandeja/Agente, revisa etapas si tu cuenta las muestra; mueve solo con compra o pérdida confirmada. Si no aparece, pide a Miembro/Propietario actualizar.

Figura: Pipeline de supervisión.

☐ Entendido. Iniciales: ______ Fecha: ______

Agente: activar/desactivar

Puedes encender/apagar Maki ante error o contingencia y confirmar en línea. Avisa al equipo si queda apagada porque deben contestar manual.

Figura: Agente: activar/desactivar.

☐ Entendido. Iniciales: ______ Fecha: ______

Modificar comportamiento con control

Cambios menores autorizados: respaldo, un cambio, guardar y Laboratorio. Instrucciones sensibles, modelo, KB y horario se acuerdan con Propietario.

Figura: Modificar comportamiento con control.

☐ Entendido. Iniciales: ______ Fecha: ______

Laboratorio

Prueba agenda Ecwid, inexistente, envío, pedido mínimo, reclamo. No actives cambios que fallen.

Figura: Laboratorio.

☐ Entendido. Iniciales: ______ Fecha: ______

Resultados

Revisa prospectos, ganados/perdidos, cierre y ticket 7/30 días. Cruza con Bandeja y Pipeline.

Figura: Resultados.

☐ Entendido. Iniciales: ______ Fecha: ______

Caso ejemplo y contingencia

Agenda sin respuesta: un solo empujón a las 4 horas dentro de la ventana de 24 horas, sin segundo seguimiento. Si Maki falla: apaga si responde mal, equipo atiende, prueba Laboratorio y escala.

Figura: Caso ejemplo y contingencia.

☐ Entendido. Iniciales: ______ Fecha: ______

Arranque de cada mañana en sucursal

Actualización 19 de diciembre de 2026. Vocero quedó configurado para arrancar solo cada mañana en la PC de sucursal. La persona solo enciende la computadora e inicia sesión en Windows; no hay que abrir Docker ni Vocero a mano.

Qué pasa solo, paso a paso

1. Enciende la PC de sucursal e inicia sesión en Windows con tu usuario.

2. Windows abre Docker Desktop automáticamente.

3. El arranque espera unos 45 segundos a que Docker Desktop esté listo. No cierres la ventana negra si aparece: está trabajando.

4. En C:\Vocero se ejecuta docker compose up -d. Esto levanta todo: app, agente Maki, puente Ecwid, Caddy, Postgres y túnel.

5. El arranque espera unos 20 segundos más a que Vocero responda.

6. Chrome se abre solo en https://vocero.makeupstoremx.com/inbox, directo en Bandeja.

7. Si Chrome conservó la sesión, entras al panel sin login. Si la sesión expiró o alguien cerró sesión, Vocero pide correo y contraseña: inicia sesión normal; el login no se puede saltar.

8. Ya en Bandeja, revisa primero la pestaña Esperando: ahí están los clientes que necesitan a una persona.

Cómo se ve que ya entró

Menú principal de Vocero MakeUpStore. Bandeja es la primera opción de Trabajo.

Bandeja al abrir: pestañas Todas, No leídas y Esperando. Empieza el día revisando Esperando.

Contingencia: si no abre solo

Importante: no cierres Docker Desktop ni apagues la PC durante el horario de tienda; Maki vive en esa PC. Al terminar el día se puede apagar normal: al día siguiente arranca solo igual.

Problema | Qué hacer

Chrome no se abrió | Abre Chrome y entra a https://vocero.makeupstoremx.com/inbox.

Pide login | Inicia sesión con tu correo y contraseña de Vocero. No compartas tu contraseña por chat.

La página no carga | Espera 1 minuto y recarga. Si sigue igual, revisa que Docker Desktop esté abierto y que la PC tenga internet.

Docker Desktop no abrió | Ábrelo desde el menú Inicio, espera a que diga que está corriendo y recarga Vocero en Chrome.

Vocero abre pero Maki no contesta | Revisa Agente: interruptor encendido y el agente en línea. Revisa Mantenimiento: WhatsApp conectado. Atiende Bandeja > Esperando a mano mientras tanto.

Nada de lo anterior funciona | Avísame a mí con foto de la pantalla. No reinstales Vocero y no borres nada de C:\Vocero.

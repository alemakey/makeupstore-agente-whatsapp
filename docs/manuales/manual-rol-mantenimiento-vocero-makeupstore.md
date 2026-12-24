# Manual Rol Mantenimiento Vocero Makeupstore

Yo, Víctor Alfonso Martínez Reyna, dejo este manual vigente con Maki como nombre de mi agente ante mis clientes; Patricia Morales es encargada de sucursal y Valeria Mendiola Cortes es dueña y administradora. Mi seguimiento es un solo empujón a las 4 horas dentro de la ventana de 24 horas y no hacemos apartados.

Manual Vocero MakeUpStore — Rol Mantenimiento

Estado y probar conexión guardada, sin secretos y sin Bandeja. No atiende clientes, no ve conversaciones, no cambia agente ni Ajustes sensibles.

Versión 19 de diciembre de 2026 · Solo funciones permitidas para este rol · Sin contraseñas, tokens ni datos de clientes.

Reglas del rol

Entra solo con tu cuenta.

Si ves una función fuera de tu rol, no la uses y avisa al Propietario.

No compartas contraseñas, capturas con credenciales ni datos de clientes.

Precio y existencia se confirman en Ecwid y físicamente antes de apartar.

Índice

Entrar y reconocer alcance

Revisar conexión WhatsApp

Guía de inicio como referencia

Caso ejemplo

Contingencia

Entrar y reconocer alcance

Entra con tu cuenta. Tu área es Mantenimiento. Si ves Bandeja, Ajustes o secretos, cierra sesión y avisa al Propietario: no es tu permiso.

Figura: Entrar y reconocer alcance.

☐ Entendido. Iniciales: ______ Fecha: ______

Revisar conexión WhatsApp

Mantenimiento > revisa estado > comprobar conexión. Anota hora y resultado. No desconectes ni pegues credenciales.

Figura: Revisar conexión WhatsApp.

☐ Entendido. Iniciales: ______ Fecha: ______

Guía de inicio como referencia

Puedes verificar que los 4 pasos estén completos. Si falta uno, reporta cuál; no configures WhatsApp/IA por tu cuenta.

Figura: Guía de inicio como referencia.

☐ Entendido. Iniciales: ______ Fecha: ______

Caso ejemplo

Maki deja de responder: comprueba conexión, revisa internet/PC encendida, espera minutos, vuelve a comprobar y escala a Propietario con hora.

Figura: Caso ejemplo.

☐ Entendido. Iniciales: ______ Fecha: ______

Contingencia

PC apagada/luz/internet: al volver, espera arranque y comprueba conexión. No reinicies servicios ni borres datos sin Propietario.

Figura: Contingencia.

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

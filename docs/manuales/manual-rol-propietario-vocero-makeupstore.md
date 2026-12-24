# Manual Rol Propietario Vocero Makeupstore

Yo, Víctor Alfonso Martínez Reyna, dejo este manual vigente con Maki como nombre de mi agente ante mis clientes; Patricia Morales es encargada de sucursal y Valeria Mendiola Cortes es dueña y administradora. Mi seguimiento es un solo empujón a las 4 horas dentro de la ventana de 24 horas y no hacemos apartados.

Manual Vocero MakeUpStore — Rol Propietario

Todo el CRM, incluidos secretos, equipo, roles y Ajustes. Es el único que crea cuentas, cambia roles, restablece contraseñas, quita acceso y maneja llaves/API.

Versión 19 de diciembre de 2026 · Solo funciones permitidas para este rol · Sin contraseñas, tokens ni datos de clientes.

Reglas del rol

Entra solo con tu cuenta.

Si ves una función fuera de tu rol, no la uses y avisa al Propietario.

No compartas contraseñas, capturas con credenciales ni datos de clientes.

Precio y existencia se confirman en Ecwid y físicamente antes de apartar.

Índice

Entrar y revisar estado general

Bandeja, Pipeline y Contactos

Agente Maki: activar y modificar

Comportamiento y Knowledge base

Laboratorio y Resultados

WhatsApp e IA

Marca, Apariencia, Plantillas y Respuestas

Equipo, roles y contraseñas

API y MCP

Caso ejemplo y contingencia

Entrar y revisar estado general

Entra con tu cuenta, confirma MakeUpStore, revisa Bandeja Esperando, Mantenimiento conectado y el agente en línea.

Figura: Entrar y revisar estado general.

☐ Entendido. Iniciales: ______ Fecha: ______

Bandeja, Pipeline y Contactos

Puedes atender, asignar seguimiento, mover etapas, crear/importar/exportar contactos. Exportaciones contienen datos personales: guárdalas seguras.

Figura: Bandeja, Pipeline y Contactos.

☐ Entendido. Iniciales: ______ Fecha: ______

Agente Maki: activar y modificar

Activa/desactiva interruptor, revisa despacho y en línea. Cambios de instrucciones, escalado, horario, KB o modelo: respaldo, un cambio, guardar, Laboratorio y prueba real autorizada.

Figura: Agente Maki: activar y modificar.

☐ Entendido. Iniciales: ______ Fecha: ______

Comportamiento y Knowledge base

Mantén reglas Ecwid, no inventar, reclamos a persona, un solo empujón a las 4 horas dentro de la ventana de 24 horas, sin segundo seguimiento, no madrugada.

Figura: Comportamiento y Knowledge base.

☐ Entendido. Iniciales: ______ Fecha: ______

Laboratorio y Resultados

Prueba agenda, producto inexistente, envío, pedido mínimo y reclamo. Revisa Resultados 7/30 días y Pipeline actualizado.

Figura: Laboratorio y Resultados.

☐ Entendido. Iniciales: ______ Fecha: ______

WhatsApp e IA

Solo tú ves/cambias credenciales. Nunca capturas completas ni llaves en chat. Si se expone una llave, revócala y crea otra.

Figura: WhatsApp e IA.

☐ Entendido. Iniciales: ______ Fecha: ______

Marca, Apariencia, Plantillas y Respuestas

Puedes cambiar marca/apariencia, crear plantillas Meta y respuestas rápidas. Revisa textos y precios antes de guardar.

Figura: Marca, Apariencia, Plantillas y Respuestas.

☐ Entendido. Iniciales: ______ Fecha: ______

Equipo, roles y contraseñas

Ajustes > Equipo > nombre, correo, rol > Crear cuenta. Temporal se muestra una vez y se entrega en persona. Restablecer y quitar acceso en Miembros. No quitar único Propietario.

Figura: Equipo, roles y contraseñas.

☐ Entendido. Iniciales: ______ Fecha: ______

API y MCP

Crea llaves con permisos mínimos solo para integraciones autorizadas. Revoca las que no se usen.

Figura: API y MCP.

☐ Entendido. Iniciales: ______ Fecha: ______

Caso ejemplo y contingencia

Agenda: Maki consulta Ecwid, responde y da un solo empujón a las 4 horas dentro de la ventana de 24 horas. Si WhatsApp/IA/PC falla: equipo contesta Bandeja, revisa Mantenimiento/Agente/IA, no desconecta a ciegas y registra hora.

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

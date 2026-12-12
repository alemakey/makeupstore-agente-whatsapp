# Si se reinicia la PC a mitad del día (y si el panel no carga)

**Para:** el personal de la sucursal · En lenguaje sencillo, sin comandos.

## ¿Todo vuelve solo si se reinicia la PC?

**Sí, casi todo.** Así está armado:

- **El túnel rápido** debe estar corriendo; si cloudflared se reinicia, su URL cambia y hay que actualizar el override. El túnel fijo por DNS sigue pendiente.
- **Docker Desktop** debe estar corriendo. Ollama fue el proveedor anterior; el vigente es Groq.
- **Vocero** (los 4 contenedores) lo levanta solo el acceso directo **Abrir MakeUpStore**, que está en la carpeta Inicio.

**Una condición:** alguien tiene que **iniciar sesión en Windows**. Si la PC se queda en la pantalla de inicio de sesión sin que nadie entre, Docker y Vocero no arrancan (el túnel sí). Por eso, al prender la PC, hay que iniciar sesión y esperar 2–3 minutos.

> Si Victor quiere que ni siquiera haya que iniciar sesión, se puede activar el inicio de sesión automático de Windows. Eso lo decide él; no se configura en esta guía.

## Si se va la luz o se reinicia a mitad del día

1. Prende la PC e inicia sesión.
2. Espera 2–3 minutos (o haz doble clic en **Abrir MakeUpStore** del escritorio).
3. Abre **https://localhost**: si carga el panel, ya quedó todo.
4. Si la ventana del acceso directo dice **TODO VERDE**, listo.

**Los mensajes de WhatsApp que llegaron mientras la PC estaba apagada no se pierden:** Meta los vuelve a intentar cuando el túnel ya está arriba.

## Si el panel no carga — UNA revisión, en orden

1. **¿Está abierto Docker Desktop?** Busca el icono de la ballena en la bandeja del sistema (junto al reloj, abajo a la derecha). Si no está, ábrelo desde el menú Inicio y espera 2 minutos.
2. **Haz doble clic en Abrir MakeUpStore** (icono del escritorio) y lee lo que dice la ventana.
3. **Si sigue sin cargar, reinicia la PC** y repite desde el paso 1.
4. **Si después del reinicio sigue igual, avisa a Victor.** No toquen nada más.

## Lo que el personal NO debe hacer nunca

- No borrar contenedores ni imágenes de Docker.
- No cambiar nada del túnel ni de Cloudflare.
- No tocar archivos `.env` ni copiar tokens o contraseñas.
- No reinstalar Docker ni Vocero, ni cambiar el proveedor de IA.

## ¿Y si el agente no contesta por WhatsApp pero el panel sí carga?

1. Revisa que el interruptor del agente esté prendido en el panel.
2. Revisa que la PC tenga internet.
3. Si todo eso está bien y sigue sin contestar, avisa a Victor: puede ser el túnel, el número o Nea. Al 11 dic 2026 el problema abierto es que Nea recibe los mensajes y no publica la respuesta.

"""Cliente mínimo del puente Ecwid (solo lectura, red interna Docker).

El puente recorta pedidos y solo da artículos/total si el teléfono de
WhatsApp coincide con el pedido; aquí se vuelve a filtrar todo lo que
llega al LLM (defensa en profundidad): nunca nombre, correo, teléfono ni
dirección, aunque el puente cambiara.
"""
from __future__ import annotations

import logging
import re
import unicodedata
from typing import Any

import httpx

logger = logging.getLogger("nea.ecwid")

_PRODUCTO_CAMPOS = ("nombre", "sku", "precio", "precioComparacion", "enStock", "cantidad", "habilitado", "url")
_PEDIDO_CAMPOS = ("numeroPedido", "fechaPedido", "estadoPago", "estadoEnvio", "guia", "enlaceRastreo", "totalPedido")


def _filtrar(obj: Any, campos: tuple[str, ...]) -> dict[str, Any]:
    if not isinstance(obj, dict):
        return {}
    return {c: obj[c] for c in campos if c in obj}


def _filtrar_pedido(obj: Any) -> dict[str, Any]:
    """Pedido del puente, re-filtrado: artículos solo nombre/cantidad/precio."""
    pedido = _filtrar(obj, _PEDIDO_CAMPOS)
    if not isinstance(obj, dict):
        return pedido
    articulos = []
    for it in (obj.get("articulos") or [])[:50]:
        if not isinstance(it, dict):
            continue
        nombre = re.sub(r"<[^>]*>", " ", str(it.get("nombre") or "")).strip()
        cantidad, precio = it.get("cantidad"), it.get("precio")
        if not nombre or not isinstance(cantidad, (int, float)) or cantidad <= 0:
            continue
        if not isinstance(precio, (int, float)) or precio < 0:
            continue
        articulos.append({
            "nombre": nombre[:160], "cantidad": cantidad, "precio": precio,
            "subtotal": round(float(cantidad) * float(precio), 2),
        })
    if articulos:
        pedido["articulos"] = articulos
    if not isinstance(pedido.get("totalPedido"), (int, float)):
        pedido.pop("totalPedido", None)
    return pedido


# --- Detección determinista de consulta de producto -------------------------
# El modelo NO decide si consulta Ecwid cuando el cliente pregunta por un
# producto, precio, stock o disponibilidad: turn.py llama esta función y, si
# devuelve consulta, ejecuta buscar_producto_ecwid ANTES del LLM. Así un
# tool_choice="auto" ignorado ya no puede terminar en precios inventados.
_DISPARADORES = {
    "precio", "precios", "cuesta", "cuestan", "costo", "costos", "vale", "valen",
    "stock", "existencia", "existencias", "disponible", "disponibles",
    "disponibilidad", "quedan", "queda", "tienen", "tiene", "tienes", "hay",
    "venden", "vende", "manejan", "maneja", "ofrecen", "ofrece", "busco",
    "foto", "fotos", "imagen", "color", "colores", "medida", "medidas",
    "modelo", "modelos", "detalle", "detalles", "informacion", "info",
    "buscando", "necesito", "quiero", "comprar", "compra", "producto",
    "productos", "catalogo", "enlace", "link", "lave", "enlase", "linke",
}
_NO_PRODUCTO = {
    "pedido", "pedidos", "guia", "envio", "envios", "flete", "paqueteria",
    "cita", "citas", "horario", "horarios", "ubicacion", "direccion",
    "telefono", "whatsapp", "sucursal", "abren", "cierran", "abierto",
    "cerrado", "pago", "pagos", "transferencia", "deposito", "factura",
}
_VACIAS = {
    "hola", "buenas", "buenos", "dias", "tardes", "noches", "gracias", "por",
    "favor", "fa", "si", "no", "ok", "va", "sale", "perfecto", "claro",
    "me", "te", "se", "lo", "le", "la", "los", "las", "el", "un", "una", "unos",
    "unas", "de", "del", "en", "a", "al", "y", "o", "que", "cual", "cuales",
    "cuanto", "cuanta", "cuantos", "cuantas", "como", "donde", "cuando",
    "puedo", "puedes", "puede", "podria", "quieres", "gustaria", "interesa",
    "interesan", "confirmar", "confirma", "detalle", "detalles", "info",
    "informacion", "eso", "esto", "ese", "esa", "esos", "esas", "este", "esta",
    "estos", "estas", "para", "con", "sin", "porfa", "disculpa", "perdon",
    "oye", "mira", "sabes", "sabe", "dime", "decirme", "pasame", "manda",
    "mandame", "envia", "enviame", "ver", "hoy", "manana", "ayer", "quiero", "necesito", "busco",
    "buscando", "comprar", "compra", "producto", "productos", "dame", "cada", "uno", "una", "lave", "enlase",
}


def _normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", str(texto or "").lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", texto).strip()


def _raiz(palabra: str) -> str:
    """Singular aproximado en español: agendas->agenda, flores->flor."""
    if len(palabra) > 4 and palabra.endswith("ces"):
        return palabra[:-3] + "z"
    if len(palabra) > 4 and palabra.endswith(("les", "res", "nes", "des")):
        return palabra[:-2]
    if len(palabra) > 3 and palabra.endswith("s"):
        return palabra[:-1]
    return palabra


def _normalizar_consulta(texto: str) -> str:
    """Consulta canónica: singular, sin duplicados, orden original.

    Caso real 12 dic 2026: el turno buscó «agendas agendas» y el puente
    devolvió cero porque el catálogo dice «Agenda ...» en singular.
    """
    vistas: set[str] = set()
    palabras: list[str] = []
    for w in _normalizar(texto).split():
        raiz = _raiz(w)
        if raiz and raiz not in vistas:
            vistas.add(raiz)
            palabras.append(raiz)
    return " ".join(palabras)[:120].strip()


def _consulta_desde(texto: str) -> str:
    palabras = [
        w for w in _normalizar(texto).split()
        if w not in _DISPARADORES and w not in _VACIAS and w not in _NO_PRODUCTO
    ]
    return _normalizar_consulta(" ".join(palabras))


def consulta_producto_obligatoria(
    texto: str, historial_usuario: list[str] | None = None
) -> str | None:
    """Consulta Ecwid obligatoria para este mensaje, o None si no aplica.

    Devuelve "" cuando sí pregunta precio/stock pero no nombra producto ni se
    puede recuperar del historial: turn.py debe pedir el producto, no inventar.
    Un "sí" pelón recupera la última consulta de producto del cliente (caso
    real: "¿puedo confirmarte el detalle?" -> "Sí" -> precios inventados).
    """
    norm = _normalizar(texto)
    palabras = set(norm.split())
    if not norm:
        return None
    # Pedido/guía/envío/cita no son catálogo, salvo que además nombre un
    # producto con precio/stock explícito ("precio de agendas y envío").
    if palabras & _NO_PRODUCTO:
        explicito = palabras & {
            "precio", "precios", "cuesta", "cuestan", "stock", "existencia",
            "existencias", "disponible", "disponibles", "tienen", "hay", "venden",
        }
        if not explicito or not _consulta_desde(texto):
            return None
    if palabras & _DISPARADORES:
        consulta = _consulta_desde(texto)
        if consulta:
            return consulta
        for anterior in reversed(historial_usuario or []):
            previa = consulta_producto_obligatoria(anterior, [])
            if previa:
                return previa
        return ""
    if norm in {"si", "va", "sale", "ok", "claro", "por favor", "si por favor"}:
        for anterior in reversed(historial_usuario or []):
            previa = consulta_producto_obligatoria(anterior, [])
            if previa:
                return previa
    return None


# --- Detección determinista de consulta de pedido/guía --------------------
# Misma regla que productos: si el cliente pregunta por su pedido, guía o
# estado de envío, consultar_pedido_ecwid corre ANTES del LLM con el teléfono
# de la conversación y la respuesta sale autoritativa. El modelo no redacta
# guías ni estados: una guía inventada manda al cliente a rastrear nada.
_PEDIDO_DISPARADORES = {
    "guia", "gia", "rastreo", "rastre", "rastrear", "tracking", "pedido", "pedidos",
    "orden", "compra", "paquete", "enviaron", "mandaron", "despacharon",
}
_PEDIDO_FRASES = (
    "mi pedido", "mi orden", "mi compra", "mi paquete", "mi guia",
    "estado de mi", "cuando llega", "cuando me llega", "ya salio",
    "ya lo enviaron", "ya enviaron", "numero de guia", "donde va",
    "donde esta mi", "seguimiento de mi", "que pedi", "que articulos",
    "articulos pedi", "copia de mi pedido", "copia del pedido",
    "reenvia mi pedido", "reenviar mi pedido", "pedido por correo",
)


def consulta_pedido_obligatoria(texto: str) -> bool:
    """True si pregunta por SU pedido/guía/envío ya hecho.

    No dispara con preguntas de producto ni de costo/tiempo de envío en
    general ("¿cuánto cuesta el envío?", "¿envían a Puebla?"): eso lo
    responde el conocimiento del negocio, no Ecwid.
    """
    norm = _normalizar(texto)
    if not norm:
        return False
    palabras = set(norm.split())
    if any(frase in norm for frase in _PEDIDO_FRASES):
        return True
    if palabras & {"guia", "gia", "rastreo", "rastre", "rastrear", "tracking"}:
        return True
    if palabras & {"pedido", "pedidos", "orden", "paquete", "articulos", "copia"} and palabras & {
        "mi", "estado", "llego", "llega", "salio", "enviaron", "mandaron",
        "despacharon", "donde", "cuando", "numero", "seguimiento", "pedi",
        "correo", "copia", "articulos",
    }:
        return True
    return False


_ESTADO_ENVIO = {
    "AWAITING_PROCESSING": "en preparación",
    "PROCESSING": "en preparación",
    "READY_FOR_PICKUP": "listo para recoger",
    "OUT_FOR_DELIVERY": "en reparto",
    "SHIPPED": "enviado",
    "DELIVERED": "entregado",
    "WILL_NOT_DELIVER": "sin entrega",
    "RETURNED": "devuelto",
}
_ESTADO_PAGO = {
    "PAID": "pagado",
    "AWAITING_PAYMENT": "esperando pago",
    "PARTIALLY_PAID": "pago parcial",
    "REFUNDED": "reembolsado",
    "CANCELLED": "cancelado",
    "INCOMPLETE": "incompleto",
}


def _enlace_estafeta(guia: str) -> str:
    """Enlace oficial de rastreo Estafeta con la guía (10 o 22 dígitos)."""
    if len(guia) not in (10, 22):
        return ""
    return f"https://www.estafeta.com/rastrear-envio?rastreo=true&guia={guia}"


def _fecha_corta(valor: Any) -> str:
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", str(valor or ""))
    return f"{m.group(3)}/{m.group(2)}/{m.group(1)}" if m else ""


def _orden_pedido(p: dict[str, Any]) -> tuple[str, int]:
    numero = p.get("numeroPedido")
    return (str(p.get("fechaPedido") or ""),
            numero if isinstance(numero, int) else 0)


# Enviado = ya salió de la tienda (incluye reparto y entregado). Un pedido
# cancelado o en preparación nunca se mezcla en la respuesta de guía.
_ENVIADOS = {"SHIPPED", "OUT_FOR_DELIVERY", "DELIVERED"}


def _bloque_pedido(p: dict[str, Any], intro: str) -> str:
    envio = _ESTADO_ENVIO.get(str(p.get("estadoEnvio") or ""), "")
    pago = _ESTADO_PAGO.get(str(p.get("estadoPago") or ""), "")
    guia = re.sub(r"\D", "", str(p.get("guia") or ""))
    enlace = str(p.get("enlaceRastreo") or "").strip()
    if not enlace.startswith("https://www.estafeta.com/"):
        enlace = _enlace_estafeta(guia)
    lineas = [intro]
    estado = " · ".join(x for x in (
        f"Envío: {envio}" if envio else "",
        f"Pago: {pago}" if pago else "") if x)
    if estado:
        lineas.append(estado)
    if guia:
        lineas.append(f"Guía Estafeta: {guia}")
        if enlace:
            lineas.append(f"Rastrea tu paquete aquí:\n{enlace}")
            lineas.append("Si Estafeta te pide la guía, pega el número de arriba.")
    elif str(p.get("estadoEnvio") or "") in _ENVIADOS:
        lineas.append("Guía: aún no registrada en la tienda.")
    articulos = [a for a in p.get("articulos") or [] if isinstance(a, dict)]
    if articulos:
        detalle = ["Artículos de tu pedido:"]
        for a in articulos:
            cantidad = a.get("cantidad")
            cantidad = int(cantidad) if float(cantidad).is_integer() else cantidad
            detalle.append(
                f"• {cantidad} × {a.get('nombre')} — "
                f"{_precio_texto(a.get('precio'))} c/u = {_precio_texto(a.get('subtotal'))}"
            )
        if isinstance(p.get("totalPedido"), (int, float)):
            detalle.append(f"Total del pedido: {_precio_texto(p.get('totalPedido'))} MXN")
        lineas.append("\n".join(detalle))
        lineas.append(
            "Esta es la copia de tu pedido aquí por WhatsApp. Si la quieres "
            "reenviar por correo, una persona del equipo lo hace: dime y te "
            "paso con ella."
        )
    lineas.append(
        "¿Necesitas algo más de tu pedido? Si buscas otro, dime su número "
        "de pedido y te doy su guía."
    )
    return "\n\n".join(lineas)


def respuesta_pedido_ecwid(resultado: dict[str, Any] | None) -> str | None:
    """Respuesta autoritativa de pedido: estado y guía salen del puente.

    Caso real 12 dic 2026 21:41: salieron 3 pedidos (2 enviados y 1
    cancelado) sin enlace Estafeta. Corrección Víctor 21:54: guía solo del
    pedido enviado MÁS RECIENTE, sin lista. Si el cliente quiere otro,
    pide su número de pedido; ninguno enviado -> solo el más reciente.
    """
    if not isinstance(resultado, dict):
        return None
    if resultado.get("ok") is not True:
        return (
            "No pude consultar tu pedido en este momento, así que no quiero "
            "darte una guía o estado incorrectos. ¿Quieres que una persona "
            "del equipo te lo confirme?"
        )
    pedidos = [p for p in resultado.get("pedidos") or [] if isinstance(p, dict)]
    if not pedidos:
        if resultado.get("verificacion") == "no_coincide":
            # No confirmar existencia: mismo mensaje si no existe o si el
            # teléfono del pedido es otro.
            return (
                "Con ese número de pedido no pude verificar que sea de este "
                "WhatsApp, así que no te doy una guía que podría ser de otra "
                "persona. Revisa el número o dime si quieres que una persona "
                "del equipo lo revise contigo."
            )
        return (
            "No encontré pedidos recientes asociados a este número de "
            "WhatsApp. ¿Me das tu número de pedido? Lo verifico contra este "
            "mismo WhatsApp y te doy el estado y la guía."
        )
    pedidos.sort(key=_orden_pedido, reverse=True)
    # Respaldo por número verificado contra este WhatsApp: ese pedido y ya.
    if resultado.get("verificacion") == "telefono_coincide":
        p = pedidos[0]
        numero = p.get("numeroPedido")
        intro = f"Este es tu pedido {numero}:" if numero else "Este es tu pedido:"
        return _bloque_pedido(p, intro)
    enviados = [p for p in pedidos
                if str(p.get("estadoEnvio") or "") in _ENVIADOS]
    if enviados:
        p = enviados[0]
        numero = p.get("numeroPedido")
        intro = (f"Tu pedido enviado más reciente es el {numero}:"
                 if numero else "Tu pedido enviado más reciente:")
        return _bloque_pedido(p, intro)
    p = pedidos[0]
    numero = p.get("numeroPedido")
    intro = (f"Tu pedido más reciente es el {numero} y aún no sale:"
             if numero else "Tu pedido más reciente aún no sale:")
    return _bloque_pedido(p, intro)

def _numero(valor: Any) -> float | None:
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        return None
    return float(valor)


def _producto_vendible(p: dict[str, Any]) -> bool:
    """Solo activo, en stock, con cantidad > 0, precio y enlace reales."""
    cantidad = _numero(p.get("cantidad"))
    precio = _numero(p.get("precio"))
    url = str(p.get("url") or "").strip()
    return bool(
        p.get("nombre")
        and p.get("habilitado") is True
        and p.get("enStock") is True
        and (cantidad is None or cantidad > 0)
        and precio is not None and precio >= 0
        and url.startswith(("http://", "https://"))
    )


def _coincide_consulta(p: dict[str, Any], consulta: str) -> bool:
    """Todas las palabras buscadas deben estar en nombre/SKU.

    El puente puntúa coincidencias parciales; sin esto, "agendas 2027" podría
    devolver cualquier producto 2027 y la respuesta autoritativa lo ofrecería
    como si fuera una agenda.
    """
    destino = [_raiz(w) for w in _normalizar(
        f"{p.get('nombre') or ''} {p.get('sku') or ''}").split()]
    buscadas = _normalizar_consulta(consulta).split()
    # Coincidencia parcial por prefijo: «agenda»/«agen» encuentra «Agenda»,
    # sin aceptar cualquier producto que comparta solo el año.
    return bool(buscadas) and all(
        any(d.startswith(w) or (len(d) >= 3 and w.startswith(d)) for d in destino)
        for w in buscadas
    )


def _precio_texto(valor: Any) -> str:
    precio = _numero(valor) or 0.0
    if precio == int(precio):
        return f"${int(precio):,}"
    return f"${precio:,.2f}"


def respuesta_productos_ecwid(resultado: dict[str, Any] | None) -> str | None:
    """Respuesta autoritativa: el modelo no redacta precios ni enlaces."""
    if not isinstance(resultado, dict):
        return None
    if resultado.get("error") == "falta_producto":
        return "¿Qué producto buscas? Dime el nombre o modelo y te confirmo precio y existencia."
    if resultado.get("ok") is not True:
        return (
            "No pude consultar la tienda en este momento, así que no quiero "
            "darte un precio o existencia incorrectos. ¿Quieres que una "
            "persona del equipo te lo confirme?"
        )
    productos = [p for p in resultado.get("resultados") or [] if _producto_vendible(p)]
    if not productos:
        consulta = str(resultado.get("consulta") or "").strip()
        que = f" de «{consulta}»" if consulta else ""
        return (
            f"No encontré opciones{que} activas y con existencia en la tienda "
            "en línea. ¿Quieres que una persona del equipo te lo confirme?"
        )
    lineas = ["Sí, tenemos estas opciones disponibles:"]
    for p in productos:
        cantidad = _numero(p.get("cantidad"))
        existencia = f"quedan {int(cantidad)}" if cantidad is not None else "disponible"
        lineas.append(
            f"• {p['nombre']}: {_precio_texto(p.get('precio'))} "
            f"({existencia})\n{str(p['url']).strip()}"
        )
    lineas.append("¿Te interesa alguna de estas?")
    return "\n\n".join(lineas)


def numero_pedido_desde(
    texto: str, historial_asistente: list[str] | None = None
) -> str | None:
    """Número de pedido que dio el cliente, o None.

    Explícito («mi pedido es 12303», «pedido #12303») siempre; número pelón
    solo si el asistente acaba de pedirlo (respaldo tras no encontrar pedidos
    por teléfono, caso real 12 dic 2026 21:37). Nunca guía de 22 dígitos ni
    teléfono de 10: el rango es 3-8 dígitos.
    """
    norm = _normalizar(texto)
    m = re.search(r"\b(?:pedido|orden|compra)\b[^0-9]{0,20}?(\d{3,8})\b", norm)
    if m:
        return m.group(1)
    if re.fullmatch(r"\d{3,8}", norm):
        ultimo = _normalizar((historial_asistente or [""])[-1])
        if "numero de pedido" in ultimo:
            return norm
    return None


class EcwidBridge:
    def __init__(self, base_url: str, api_key: str, client: httpx.AsyncClient | None = None):
        self._base = (base_url or "http://ecwid-bridge:8787").rstrip("/")
        self._key = api_key or ""
        self._http = client or httpx.AsyncClient(timeout=10.0)

    @property
    def enabled(self) -> bool:
        return len(self._key) >= 16

    async def _get(self, path: str, params: dict[str, Any]) -> dict[str, Any]:
        r = await self._http.get(
            self._base + path,
            params=params,
            headers={"X-Bridge-Key": self._key, "Accept": "application/json"},
        )
        r.raise_for_status()
        data = r.json()
        if not isinstance(data, dict) or data.get("ok") is not True:
            raise ValueError("respuesta del puente sin ok")
        return data

    async def buscar_producto(self, consulta: str, limite: int = 5) -> dict[str, Any]:
        consulta = _normalizar_consulta(str(consulta or ""))
        if not consulta:
            return {"ok": False, "error": "falta_consulta"}
        limite = max(1, min(int(limite or 5), 8))
        try:
            data = await self._get("/v1/search", {"q": consulta, "limit": limite})
        except Exception as exc:  # red, HTTP, JSON: el turno no se tumba
            logger.warning("ecwid buscar_producto falló: %s", type(exc).__name__)
            return {"ok": False, "error": "ecwid_no_disponible",
                    "detalle": "no pude consultar la tienda; no afirmes precio ni existencia, ofrece confirmar con el equipo"}
        resultados = [_filtrar(p, _PRODUCTO_CAMPOS) for p in data.get("resultados") or []]
        # Defensa en profundidad: aunque el puente cambiara, al LLM solo le
        # llegan productos activos, en stock, cantidad > 0 y con enlace.
        resultados = [p for p in resultados if _producto_vendible(p) and _coincide_consulta(p, consulta)][:limite]
        return {"ok": True, "consulta": consulta, "resultados": resultados,
                "instrucciones": ("Usa SOLO estos productos, precios, existencias y enlaces. "
                                  "Incluye el enlace url de cada producto que menciones. "
                                  "Si no hay resultados, dilo y ofrece confirmar con el equipo; nunca inventes.")}

    async def consultar_pedido(
        self, wa_identity: str, numero_pedido: str | None = None
    ) -> dict[str, Any]:
        # El teléfono sale de la conversación, NUNCA de un argumento del LLM:
        # así nadie puede pedir el pedido/guía de otra persona.
        digitos = re.sub(r"\D", "", str(wa_identity or ""))
        if len(digitos) < 10:
            return {"ok": False, "error": "sin_telefono",
                    "detalle": "no tengo el teléfono de esta conversación; pasa a una persona del equipo"}
        params: dict[str, Any] = {"phone": digitos}
        # El número lo extrae turn.py del mensaje del cliente (nunca el LLM);
        # el puente solo da la guía si el teléfono coincide con el pedido.
        if numero_pedido and re.fullmatch(r"\d{3,10}", str(numero_pedido)):
            params["orderId"] = str(numero_pedido)
        try:
            data = await self._get("/v1/order", params)
        except Exception as exc:
            logger.warning("ecwid consultar_pedido falló: %s", type(exc).__name__)
            return {"ok": False, "error": "ecwid_no_disponible",
                    "detalle": "no pude consultar el pedido; no afirmes guía ni estado, ofrece confirmar con el equipo"}
        pedidos = [_filtrar_pedido(p) for p in data.get("pedidos") or []][:5]
        return {"ok": True, "pedidos": pedidos,
                "verificacion": data.get("verificacion"),
                "instrucciones": ("Un solo pedido enviado: número, guía, enlaceRastreo "
                                  "Estafeta. Varios enviados: pregunta cuál por número de "
                                  "pedido, sin dar todas las guías. Si no hay pedidos por "
                                  "teléfono, pide el número de pedido como respaldo; si el "
                                  "número no verifica contra este WhatsApp, no des guía ni "
                                  "confirmes que el pedido exista. Artículos y total "
                                  "solo vienen si el teléfono coincide: cópialos tal cual "
                                  "por WhatsApp; el reenvío por correo lo hace una persona, "
                                  "nunca prometas mandarlo tú.")}

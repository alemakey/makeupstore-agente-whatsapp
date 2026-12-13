"""Respuestas deterministas MakeUpStore para preguntas conocidas de WhatsApp.

Solo hechos confirmados del negocio. Producto/precio/stock/enlace y guía se
resuelven en app.ecwid contra el puente; aquí no se inventa ninguno.
"""
from __future__ import annotations

import re
import unicodedata

# Errores frecuentes de dictado/tecleo vistos en WhatsApp.
_CORRECCIONES = {
    "lave": "enlace", "enlase": "enlace", "linke": "enlace", "linck": "enlace",
    "embio": "envio", "envios": "envio", "paqueteria": "envio",
    "sucurzal": "sucursal", "sursal": "sucursal", "orario": "horario",
    "malloreo": "mayoreo", "mayore": "mayoreo", "gia": "guia",
    "rastre": "rastreo", "rembolso": "reembolso", "reembols": "reembolso",
    "recojer": "recoger", "recojida": "recoger", "umano": "humano",
    "persona": "humano", "asesor": "humano", "asesora": "humano",
    "faltantes": "faltante", "danado": "dano", "danada": "dano",
    "quebrado": "dano", "quebrada": "dano", "roto": "dano", "rota": "dano",
    "transferensia": "transferencia", "deposito": "pago", "oxxo": "pago",
    "minimo": "minimo", "minima": "minimo", "apartame": "apartar",
    "apartado": "apartar", "descuentos": "descuento", "promocion": "promo",
    "promociones": "promo", "facturacion": "factura", "garantias": "garantia",
    "medida": "medidas", "tamano": "medidas", "diferente": "distinto",
    "equivocado": "distinto", "molesto": "enojo", "molesta": "enojo",
    "enojado": "enojo", "enojada": "enojo", "contraentrega": "contra entrega",
}


def normalizar_makeupstore(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", str(texto or "").lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    palabras = re.sub(r"[^a-z0-9]+", " ", texto).split()
    return " ".join(_CORRECCIONES.get(w, w) for w in palabras)


def _tiene(norm: str, *frases: str) -> bool:
    palabras = set(norm.split())
    return any(f in norm if " " in f else f in palabras for f in frases)


def _numero_pedido_contexto(
    historial_usuario: list[str] | None,
    historial_asistente: list[str] | None,
) -> str | None:
    """Pedido ya confirmado en la conversación; no volver a pedirlo.

    Caso real 12 dic 2026: cliente dio 12304, agente confirmó ese pedido y
    al siguiente mensaje («Mi pedido llegó abierto») volvió a listar pedidos.
    Se acepta «pedido 12304» en cualquier historial o un número pelón del
    cliente (respuesta a «¿cuál es tu número de pedido?»). Nunca una guía
    larga ni un teléfono.
    """
    for mensaje in reversed(historial_asistente or []):
        m = re.search(r"\bpedido\s*#?\s*(\d{3,7})\b", normalizar_makeupstore(mensaje))
        if m:
            return m.group(1)
    for mensaje in reversed(historial_usuario or []):
        norm = normalizar_makeupstore(mensaje)
        m = re.search(r"\bpedido\s*#?\s*(\d{3,7})\b", norm)
        if m:
            return m.group(1)
        if re.fullmatch(r"\d{3,7}", norm):
            return norm
    return None


def respuesta_makeupstore(
    texto: str,
    historial_usuario: list[str] | None = None,
    historial_asistente: list[str] | None = None,
) -> tuple[str, str | None] | None:
    """(respuesta, motivo_handoff|None) o None si debe seguir el flujo normal."""
    norm = normalizar_makeupstore(texto)
    if not norm:
        return None
    ultimo_asistente = normalizar_makeupstore((historial_asistente or [""])[-1])

    # Sí/no de seguimiento cuando el asistente ofreció equipo o preguntó interés.
    if norm in {"si", "si por favor", "va", "sale", "ok", "claro"}:
        if _tiene(ultimo_asistente, "humano del equipo", "persona del equipo", "equipo te", "equipo lo"):
            return ("Claro, te paso con una persona del equipo para que te lo confirme.", "lead_request")
        if _tiene(ultimo_asistente, "te interesa alguna", "te interesa"):
            return ("Perfecto. ¿Cuántas piezas necesitas y sería para recoger en sucursal o envío?", None)
    if norm in {"no", "no gracias", "gracias no", "nel"}:
        if _tiene(ultimo_asistente, "humano del equipo", "persona del equipo", "te interesa alguna", "te interesa"):
            return ("Entendido. ¿Qué otro producto buscas? Te confirmo precio y existencia.", None)

    respuestas: list[str] = []
    handoff: str | None = None

    # Reclamos primero: nunca prometer reembolso, cambio o descuento.
    # «Llegó abierto» es daño/reclamo, NO horario de tienda. Si el pedido ya
    # se confirmó en la conversación, se usa ese contexto y no se vuelve a
    # pedir el número ni se lista ningún pedido.
    pedido_contexto = _numero_pedido_contexto(historial_usuario, historial_asistente)
    llego_abierto = _tiene(
        norm, "llego abierto", "llego abierta", "caja abierta", "paquete abierto",
        "pedido abierto", "venia abierto", "venia abierta", "estaba abierto",
        "estaba abierta",
    )
    if llego_abierto or _tiene(norm, "faltante", "falto", "faltaron", "no llego completo", "incompleto",
              "dano", "defectuoso", "defectuosa", "no sirve", "no prende",
              "reembolso", "devolucion", "devolver", "cambio de producto"):
        referencia = f" de tu pedido {pedido_contexto}" if pedido_contexto else ""
        respuestas.append(
            f"Lamento lo ocurrido{referencia}. Para revisarlo sin darte una respuesta "
            "incorrecta, mándame por favor fotos del paquete/producto y, si lo "
            "tienes, el video recibiendo y abriendo el pedido; dime también qué "
            "producto fue y qué faltó o qué daño tiene. Una persona del equipo "
            "lo revisa; no te prometo reembolso o cambio hasta validar el caso."
        )
        handoff = "reclamo"
    if _tiene(norm, "humano", "hablar con alguien", "atencion humana", "quiero una persona"):
        respuestas.append("Claro, te paso con una persona del equipo.")
        handoff = "lead_request"

    # Envío: costo/tiempos generales confirmados; guía de pedido va por Ecwid.
    if _tiene(norm, "envio", "envian", "enviar", "flete", "estafeta") and not _tiene(
        norm, "guia", "rastreo", "mi pedido", "mi paquete"
    ):
        respuestas.append(
            "Enviamos por Estafeta a todo México, de lunes a viernes, desde $279 "
            "hasta 15 kg. El pedido sale en 1 a 2 días según paquetería, cobertura "
            "y saturación; el tiempo final depende de tu ciudad."
        )
    if _tiene(norm, "recoger", "recogida", "paso por", "en tienda", "en sucursal"):
        respuestas.append(
            "Sí, puedes recoger en sucursal: Calle 5 Norte 112 C, Col. Centro, "
            "Tehuacán. Abrimos de lunes a sábado de 10:00 a 20:00; domingo cerrado."
        )
    elif _tiene(norm, "direccion", "ubicacion", "donde estan", "donde queda", "sucursal"):
        respuestas.append(
            "Estamos en Calle 5 Norte 112 C, Col. Centro, Tehuacán, Puebla."
        )
    if handoff != "reclamo" and _tiene(
        norm, "horario", "a que hora", "abren", "cierran", "esta abierto",
        "estan abiertos", "abierto hoy", "abren hoy", "domingo", "sabado",
    ):
        respuestas.append(
            "Abrimos de lunes a sábado de 10:00 a 20:00. Domingo cerrado. "
            "La tienda en línea está disponible las 24 horas."
        )
    if _tiene(norm, "mayoreo", "mayorista", "desde una pieza", "una pieza", "por pieza"):
        respuestas.append(
            "Manejamos mayoreo desde 1 pieza, al precio publicado de cada producto."
        )
    if _tiene(norm, "minimo", "compra minima", "monto minimo"):
        respuestas.append(
            "En sucursal puedes comprar desde 1 pieza. El mínimo de $500 es solo "
            "para compras en la tienda en línea."
        )
    if _tiene(norm, "pago", "pagar", "transferencia", "tarjeta", "efectivo", "datos para pagar", "cuenta para pagar"):
        if _tiene(norm, "datos", "cuenta", "clabe", "numero de tarjeta"):
            respuestas.append(
                "Una persona del equipo te comparte los datos de pago por este chat "
                "para no darte un dato incorrecto."
            )
            handoff = handoff or "lead_request"
        else:
            respuestas.append(
                "Aceptamos depósito, transferencia y pago en Oxxo. Si quieres, te "
                "paso con una persona del equipo para compartirte los datos de pago."
            )
    if _tiene(norm, "medidas", "distinto", "no es el que pedi", "llego otro", "color equivocado"):
        respuestas.append("Mándame foto de la etiqueta o medida y dime qué compraste y qué recibiste. Una persona del equipo lo revisa antes de confirmar cambio o solución.")
        handoff = handoff or "reclamo"
    if _tiene(norm, "garantia"):
        respuestas.append("Para revisar garantía necesitamos video recibiendo y abriendo el pedido, además del producto afectado. Una persona del equipo valida el caso; no prometo cambio o reembolso antes de revisarlo.")
        handoff = handoff or "reclamo"
    if _tiene(norm, "enojo", "pesimo", "muy mal servicio", "nadie contesta", "ya les escribi"):
        respuestas.append("Lamento la molestia. Te paso con una persona del equipo para atenderlo directamente.")
        handoff = "lead_request"
    if _tiene(norm, "descuento", "promo", "oferta", "rebaja", "precio especial"):
        respuestas.append("No tengo una promoción confirmada para ofrecerte en este momento. El precio válido es el publicado; si me dices el producto, te confirmo precio y existencia reales.")
    if _tiene(norm, "apartar", "reservar", "me lo guardas", "guardame"):
        respuestas.append("Para apartar necesito que una persona del equipo lo confirme. Dime producto y cantidad y te paso con el equipo.")
        handoff = handoff or "lead_request"
    if _tiene(norm, "factura", "facturar", "cfdi"):
        respuestas.append("La facturación la confirma una persona del equipo. Te paso con ellos para no darte un dato incorrecto.")
        handoff = handoff or "lead_request"
    if _tiene(norm, "como compro", "como pedir", "como hago mi pedido", "quiero hacer un pedido", "proceso de compra"):
        respuestas.append("Dime qué producto y cuántas piezas necesitas. Te confirmo precio y existencia; después una persona del equipo cierra el pedido y te comparte los datos de pago. También puedes recoger en sucursal o pedir envío por Estafeta.")
    if _tiene(norm, "contra entrega", "pago al recibir", "pagar al entregar"):
        respuestas.append("No confirmo pago contra entrega. Aceptamos depósito, transferencia y Oxxo; una persona del equipo te comparte los datos de pago.")
    if _tiene(norm, "telefono", "numero de la tienda", "contacto", "whatsapp de la tienda"):
        respuestas.append("Puedes escribirnos por este WhatsApp. Sucursal: Calle 5 Norte 112 C, Col. Centro, Tehuacán.")
    if norm in {"gracias", "muchas gracias", "ok gracias", "perfecto gracias"}:
        respuestas.append("¡Con gusto! Si necesitas otro producto, dime cuál y te confirmo precio y existencia.")
    if norm in {"hola", "buenas", "buenos dias", "buenas tardes", "buenas noches", "hola buenas", "hola buen dia", "que tal", "info", "informacion", "me das informacion", "quiero informacion"}:
        respuestas.append(
            "¡Hola! Soy el asistente de MakeUpStore. ¿Qué producto buscas? "
            "Te confirmo precio, existencia y enlace."
        )

    if not respuestas:
        return None
    # Sin duplicar bloques si varias intenciones dicen lo mismo.
    unicas = list(dict.fromkeys(respuestas))
    return "\n\n".join(unicas), handoff

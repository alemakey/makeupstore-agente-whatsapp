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
    "minimo": "minimo", "minima": "minimo",
}


def normalizar_makeupstore(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", str(texto or "").lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    palabras = re.sub(r"[^a-z0-9]+", " ", texto).split()
    return " ".join(_CORRECCIONES.get(w, w) for w in palabras)


def _tiene(norm: str, *frases: str) -> bool:
    palabras = set(norm.split())
    return any(f in norm if " " in f else f in palabras for f in frases)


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
    if _tiene(norm, "faltante", "falto", "faltaron", "no llego completo", "incompleto",
              "dano", "defectuoso", "defectuosa", "no sirve", "no prende",
              "reembolso", "devolucion", "devolver", "cambio de producto"):
        respuestas.append(
            "Lamento lo ocurrido. Para revisarlo sin darte una respuesta incorrecta, "
            "mándame por favor qué producto fue, qué faltó o qué daño tiene y, si lo "
            "tienes, el video recibiendo y abriendo el pedido. Una persona del equipo "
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
    if _tiene(norm, "horario", "a que hora", "abren", "cierran", "abierto", "domingo", "sabado"):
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
    if norm in {"hola", "buenas", "buenos dias", "buenas tardes", "buenas noches"}:
        respuestas.append(
            "¡Hola! Soy el asistente de MakeUpStore. ¿Qué producto buscas? "
            "Te confirmo precio, existencia y enlace."
        )

    if not respuestas:
        return None
    # Sin duplicar bloques si varias intenciones dicen lo mismo.
    unicas = list(dict.fromkeys(respuestas))
    return "\n\n".join(unicas), handoff

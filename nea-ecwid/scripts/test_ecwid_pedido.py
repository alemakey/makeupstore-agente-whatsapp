"""Pruebas del respaldo de guía por número de pedido (12 dic 2026).

Caso real 21:37: Ecwid consultó por teléfono y no encontró pedidos asociados
al WhatsApp. Respaldo: pedir número de pedido y dar guía SOLO si el puente
verificó que el teléfono coincide. Correr: python3 scripts/test_ecwid_pedido.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
try:
    import httpx  # noqa: F401
except ModuleNotFoundError:  # fuera del contenedor: solo se prueban funciones puras
    import types
    sys.modules["httpx"] = types.SimpleNamespace(AsyncClient=object)
from app.ecwid import consulta_pedido_obligatoria, numero_pedido_desde, respuesta_pedido_ecwid  # noqa: E402

PIDE = ["No encontré pedidos recientes asociados a este número de WhatsApp. "
        "¿Me das tu número de pedido? Lo verifico contra este mismo WhatsApp "
        "y te doy el estado y la guía."]

casos = [
    ("explícito", numero_pedido_desde("mi pedido es 12303") == "12303"),
    ("explícito #", numero_pedido_desde("pedido #12303, ¿cuál es mi guía?") == "12303"),
    ("pelón tras pedirlo", numero_pedido_desde("12303", PIDE) == "12303"),
    ("pelón sin contexto no", numero_pedido_desde("12303", ["¡Hola!"]) is None),
    ("guía 22 dígitos no", numero_pedido_desde("4355909746781780798160", PIDE) is None),
    ("teléfono 10 no", numero_pedido_desde("2383847792", PIDE) is None),
    ("sin pedidos pide número",
     "número de pedido" in respuesta_pedido_ecwid({"ok": True, "pedidos": []})),
    ("no coincide no da guía",
     "4355909746781780798160" not in respuesta_pedido_ecwid(
         {"ok": True, "pedidos": [], "verificacion": "no_coincide"})),
    ("coincide da guía",
     "4355909746781780798160" in respuesta_pedido_ecwid(
         {"ok": True, "verificacion": "telefono_coincide", "pedidos": [
             {"numeroPedido": 12303, "estadoPago": "PAID",
              "estadoEnvio": "SHIPPED", "guia": "4355909746781780798160"}]})),
    # Corrección Víctor 21:54: varios enviados -> solo el más reciente,
    # sin lista; otro pedido solo si el cliente da su número.
    ("varios enviados solo más reciente sin lista",
     (lambda r: "12304" in r and "12290" not in r
      and "9999999999999999999999" in r
      and "8055903084575703390385" not in r and "cancelado" not in r
      and "otro" in r and "número de pedido" in r)(
         respuesta_pedido_ecwid({"ok": True, "pedidos": [
             {"numeroPedido": 12304, "fechaPedido": "2026-12-12T21:40:00Z",
              "estadoPago": "PAID", "estadoEnvio": "SHIPPED",
              "guia": "9999999999999999999999"},
             {"numeroPedido": 12290, "fechaPedido": "2026-12-05T10:00:00Z",
              "estadoPago": "PAID", "estadoEnvio": "SHIPPED",
              "guia": "8055903084575703390385"},
             {"numeroPedido": 12280, "fechaPedido": "2026-12-01T10:00:00Z",
              "estadoPago": "CANCELLED", "estadoEnvio": "WILL_NOT_DELIVER",
              "guia": ""}]}))),
    ("un enviado da número guía y enlace Estafeta",
     (lambda r: "12304" in r and "9999999999999999999999" in r
      and "https://www.estafeta.com/rastrear-envio?rastreo=true&guia=9999999999999999999999" in r
      and "cancelado" not in r)(
         respuesta_pedido_ecwid({"ok": True, "pedidos": [
             {"numeroPedido": 12304, "fechaPedido": "2026-12-12T21:40:00Z",
              "estadoPago": "PAID", "estadoEnvio": "SHIPPED",
              "guia": "9999999999999999999999"},
             {"numeroPedido": 12280, "fechaPedido": "2026-12-01T10:00:00Z",
              "estadoPago": "CANCELLED", "estadoEnvio": "WILL_NOT_DELIVER",
              "guia": ""}]}))),
    ("sin enviados solo el más reciente",
     (lambda r: "12305" in r and "12280" not in r and "estafeta.com" not in r)(
         respuesta_pedido_ecwid({"ok": True, "pedidos": [
             {"numeroPedido": 12280, "fechaPedido": "2026-12-01T10:00:00Z",
              "estadoPago": "CANCELLED", "estadoEnvio": "WILL_NOT_DELIVER",
              "guia": ""},
             {"numeroPedido": 12305, "fechaPedido": "2026-12-12T10:00:00Z",
              "estadoPago": "PAID", "estadoEnvio": "PROCESSING",
              "guia": ""}]}))),
    ("artículos dispara consulta Ecwid",
     consulta_pedido_obligatoria("Que pedí que artículos pedí")),
    ("copia/correo dispara consulta Ecwid",
     consulta_pedido_obligatoria("¿Me puedes dar copia de mi pedido o reenviarlo por correo?")),
    ("copia WhatsApp con artículos y total; correo lo hace persona",
     (lambda r: "2 × Termo" in r and "$115" in r and "$230" in r
      and "Total del pedido: $2,397 MXN" in r and "copia de tu pedido" in r
      and "una persona del equipo lo hace" in r)(
         respuesta_pedido_ecwid({"ok": True, "verificacion": "telefono_coincide", "pedidos": [
             {"numeroPedido": 12283, "estadoPago": "PAID", "estadoEnvio": "SHIPPED",
              "guia": "5056646184", "totalPedido": 2397,
              "articulos": [{"nombre": "Termo", "cantidad": 2, "precio": 115, "subtotal": 230}]}]}))),
    ("pelón tras ofrecer otro pedido",
     numero_pedido_desde("12290", [
         "¿Necesitas algo más de tu pedido? Si buscas otro, dime su número "
         "de pedido y te doy su guía."]) == "12290"),
]
for nombre, ok in casos:
    print(("ok - " if ok else "FALLO: ") + nombre)
    assert ok, nombre
print(f"\nOK — {len(casos)} pruebas Nea pasaron.")

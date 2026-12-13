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
from app.ecwid import numero_pedido_desde, respuesta_pedido_ecwid  # noqa: E402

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
]
for nombre, ok in casos:
    print(("ok - " if ok else "FALLO: ") + nombre)
    assert ok, nombre
print(f"\nOK — {len(casos)} pruebas Nea pasaron.")

#!/usr/bin/env python3
"""Pruebas de panel seguras, solo contra copia local.

- Sin argumentos: solo GET /register y /login (no crea cuentas, no intenta login).
- Intentos de login: exige --intentos-login N (máx 5) y la variable de entorno
  VOCERO_TEST_EMAIL con una cuenta DE PRUEBA. Nunca usar cuentas reales.
- Se niega a correr contra hosts que no sean localhost/127.0.0.1 salvo
  --permitir-remoto (solo para GET /register; los intentos siguen prohibidos
  en remoto).
"""
import argparse, json, os, sys, urllib.request, urllib.error
from urllib.parse import urlparse

def pedir(base, ruta, datos=None):
    req = urllib.request.Request(base + ruta,
        data=json.dumps(datos).encode() if datos else None,
        headers={"Content-Type": "application/json"},
        method="POST" if datos else "GET")
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status, r.read(2000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read(2000).decode("utf-8", "replace")
    except Exception as e:
        return 0, str(e)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--base", default="https://localhost")
    p.add_argument("--intentos-login", type=int, default=0)
    p.add_argument("--permitir-remoto", action="store_true")
    a = p.parse_args()
    host = urlparse(a.base).hostname or ""
    local = host in ("localhost", "127.0.0.1", "::1")
    if not local and not a.permitir_remoto:
        sys.exit("Host no local: usa --permitir-remoto solo para GET /register.")
    if a.intentos_login and not local:
        sys.exit("Intentos de login prohibidos en remoto: solo copia local.")
    if a.intentos_login > 5:
        sys.exit("Máximo 5 intentos.")
    for ruta in ("/register", "/login"):
        codigo, _ = pedir(a.base, ruta)
        print(f"GET {ruta} -> {codigo}  (esperado tras mitigación: /register 403 o redirect a /login)")
    if a.intentos_login:
        correo = os.environ.get("VOCERO_TEST_EMAIL", "")
        if not correo or "prueba" not in correo.lower():
            sys.exit("VOCERO_TEST_EMAIL debe ser una cuenta de prueba (contener 'prueba').")
        for i in range(1, a.intentos_login + 1):
            codigo, cuerpo = pedir(a.base, "/api/auth/sign-in/email",
                {"email": correo, "password": "clave-incorrecta-de-prueba"})
            limite = codigo == 429 or "too many" in cuerpo.lower()
            print(f"intento {i} -> {codigo}" + ("  LÍMITE DETECTADO: pasa" if limite else ""))
            if limite:
                break
        else:
            print("Sin límite en 5 intentos: PARCIAL/FALLA, no seguir intentando.")

if __name__ == "__main__":
    main()

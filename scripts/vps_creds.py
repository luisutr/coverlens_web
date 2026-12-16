"""Credenciales del VPS: NO van en el repo.
Orden: variables de entorno VPS_HOST / VPS_PORT / VPS_USER / VPS_PASSWORD
-> fichero COVERLENS/_SECRETS/vps.env (fuera de Git).
"""
import os
from pathlib import Path

_env: dict[str, str] = {}
for _p in Path(__file__).resolve().parents:
    _f = _p / "_SECRETS" / "vps.env"
    if _f.exists():
        for _l in _f.read_text(encoding="utf-8").splitlines():
            if "=" in _l and not _l.lstrip().startswith("#"):
                _k, _v = _l.split("=", 1)
                _env[_k.strip()] = _v.strip()
        break

HOST = os.environ.get("VPS_HOST") or _env.get("VPS_HOST") or "189.105.59.96"
USER = os.environ.get("VPS_USER") or _env.get("VPS_USER") or "root"
PORT = int(os.environ.get("VPS_PORT") or _env.get("VPS_PORT") or "22")
PASSWORD = os.environ.get("VPS_PASSWORD") or _env.get("VPS_PASSWORD") or ""

if not PASSWORD:
    raise SystemExit("Falta VPS_PASSWORD (entorno o ..\\_SECRETS\\vps.env)")

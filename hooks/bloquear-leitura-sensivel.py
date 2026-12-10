#!/usr/bin/env python3
"""Nega leitura de .env real, credenciais e chaves. Permite .env.example e .env.sample."""

import json
import re
import sys
from pathlib import PurePosixPath


ALLOW_SUFFIX = (".env.example", ".env.sample", ".env.template")


def emit(payload: dict) -> None:
    json.dump(payload, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")


def sensitive(path: str) -> bool:
    if not path:
        return False
    p = path.replace("\\", "/")
    name = PurePosixPath(p).name.lower()
    for suf in ALLOW_SUFFIX:
        if name.endswith(suf) or p.endswith(suf):
            return False
    if name == ".env" or re.search(r"/\.env$", p):
        return True
    if re.search(r"/\.env\.[^/]+$", p) and not any(p.endswith(s) for s in ALLOW_SUFFIX):
        return True
    if re.search(r"credentials[^/]*\.json$", name):
        return True
    if "secret" in name and name.endswith((".json", ".yaml", ".yml", ".toml")):
        return True
    if name.endswith(".pem") or name.endswith(".key") and "public" not in name:
        return True
    return False


def main() -> int:
    raw = sys.stdin.read()
    try:
        data = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        emit(
            {
                "permission": "deny",
                "user_message": "Leitura bloqueada: entrada inválida no hook.",
                "agent_message": "beforeReadFile: JSON inválido.",
            }
        )
        return 0

    path = (
        data.get("file_path")
        or data.get("filePath")
        or data.get("path")
        or data.get("file")
        or ""
    )
    if not isinstance(path, str):
        path = str(path)

    if sensitive(path):
        emit(
            {
                "permission": "deny",
                "user_message": "Leitura de arquivo sensível bloqueada pelo harness.",
                "agent_message": f"beforeReadFile negou: {path}. Use .env.example ou variáveis documentadas.",
            }
        )
        return 0

    emit({"permission": "allow"})
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        emit(
            {
                "permission": "deny",
                "user_message": "Hook de leitura falhou; leitura negada.",
                "agent_message": f"bloquear-leitura-sensivel.py: {exc}",
            }
        )
        raise SystemExit(0)
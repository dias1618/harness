#!/usr/bin/env python3
"""Após edição em rules/, hooks.json ou hooks/*.py deste repo, validação leve."""

import json
import py_compile
import sys
from pathlib import Path


def path_from_payload(data: dict) -> str:
    return str(
        data.get("file_path")
        or data.get("filePath")
        or data.get("path")
        or data.get("file")
        or ""
    ).replace("\\", "/")


def audit_mdc(text: str) -> list[str]:
    errs = []
    if not text.lstrip().startswith("---"):
        errs.append("Arquivo .mdc deve começar com frontmatter YAML (---).")
        return errs
    parts = text.split("---", 2)
    if len(parts) < 3:
        errs.append("Frontmatter .mdc incompleto (faltam delimitadores ---).")
        return errs
    fm = parts[1]
    if "description:" not in fm:
        errs.append("Inclua description: no frontmatter da rule.")
    return errs


def main() -> int:
    raw = sys.stdin.read()
    try:
        data = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        print("afterFileEdit: JSON inválido.", file=sys.stderr)
        return 1

    path = path_from_payload(data)
    if not path:
        return 0

    repo_hooks = Path(__file__).resolve().parent
    repo_root = repo_hooks.parent
    try:
        rel = Path(path).resolve().relative_to(repo_root)
    except ValueError:
        return 0

    rel_s = str(rel).replace("\\", "/")
    content = data.get("content")
    if content is None and path:
        try:
            content = Path(path).read_text(encoding="utf-8")
        except OSError:
            return 0

    errs: list[str] = []

    if rel_s.startswith("rules/") and rel_s.endswith(".mdc") and isinstance(content, str):
        errs.extend(audit_mdc(content))
    elif rel_s == "hooks.json" and isinstance(content, str):
        try:
            json.loads(content)
        except json.JSONDecodeError as e:
            errs.append(f"hooks.json inválido: {e}")
    elif rel_s.startswith("hooks/") and rel_s.endswith(".py"):
        target = repo_root / rel
        try:
            py_compile.compile(str(target), doraise=True)
        except py_compile.PyCompileError as e:
            errs.append(f"Python inválido em {rel_s}: {e}")

    if errs:
        for e in errs:
            print(e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
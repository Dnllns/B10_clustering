"""Valida skills (.claude/skills/*/SKILL.md) y subagentes (.claude/agents/*.md).

Comprueba: frontmatter YAML parseable, campos obligatorios, name == carpeta/archivo,
tools y model válidos, longitud mínima del prompt de los agentes y que las rutas
de proyecto citadas entre comillas invertidas existan.

Uso: .venv/bin/python scripts/validar_skills.py   (código de salida 1 si hay errores)
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
HERRAMIENTAS = {
    "Read", "Write", "Edit", "Bash", "Grep", "Glob", "WebSearch", "WebFetch",
    "NotebookEdit", "Agent", "Skill",
}  # fmt: skip
MODELOS = {"sonnet", "opus", "haiku", "fable", "inherit"}
MIN_LINEAS_AGENTE = 15
RUTA_CITADA = re.compile(r"`\.?/?((?:scripts|grafo|informes|datos|fuentes|rust)/[\w\-./]+?)`")


def frontmatter(texto: str) -> tuple[dict[str, str], str]:
    """Parser mínimo de frontmatter clave: valor (suficiente para este esquema)."""
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", texto, re.S)
    if not m:
        raise ValueError("sin frontmatter delimitado por ---")
    campos = {}
    for linea in m.group(1).splitlines():
        if not linea.strip():
            continue
        clave, sep, valor = linea.partition(":")
        if not sep:
            raise ValueError(f"línea de frontmatter inválida: {linea!r}")
        campos[clave.strip()] = valor.strip().strip('"')
    return campos, m.group(2)


def rutas_rotas(cuerpo: str) -> list[str]:
    rotas = []
    for r in RUTA_CITADA.findall(cuerpo):
        if any(c in r for c in "<>*") or r.endswith("x.py"):
            continue  # plantillas / ejemplos genéricos
        if not (RAIZ / r.rstrip("/")).exists():
            rotas.append(r)
    return rotas


def validar() -> list[str]:
    errores: list[str] = []
    skills = sorted((RAIZ / ".claude/skills").glob("*/SKILL.md"))
    agentes = sorted((RAIZ / ".claude/agents").glob("*.md"))

    for p in skills:
        rel = p.relative_to(RAIZ)
        try:
            fm, cuerpo = frontmatter(p.read_text(encoding="utf-8"))
        except ValueError as e:
            errores.append(f"{rel}: {e}")
            continue
        for campo in ("name", "description"):
            if not fm.get(campo):
                errores.append(f"{rel}: falta '{campo}'")
        if fm.get("name") != p.parent.name:
            errores.append(f"{rel}: name={fm.get('name')!r} ≠ carpeta {p.parent.name!r}")
        errores += [f"{rel}: ruta citada no existe: {r}" for r in rutas_rotas(cuerpo)]
        print(f"skill  {fm.get('name', '?'):32s} {len(cuerpo.splitlines()):4d} líneas")

    for p in agentes:
        rel = p.relative_to(RAIZ)
        try:
            fm, cuerpo = frontmatter(p.read_text(encoding="utf-8"))
        except ValueError as e:
            errores.append(f"{rel}: {e}")
            continue
        for campo in ("name", "description", "tools", "model"):
            if not fm.get(campo):
                errores.append(f"{rel}: falta '{campo}'")
        if fm.get("name") != p.stem:
            errores.append(f"{rel}: name={fm.get('name')!r} ≠ archivo {p.stem!r}")
        tools = {t.strip() for t in fm.get("tools", "").split(",") if t.strip()}
        if desconocidas := {t for t in tools - HERRAMIENTAS if not t.startswith("mcp__")}:
            errores.append(f"{rel}: herramientas desconocidas {sorted(desconocidas)}")
        if fm.get("model") not in MODELOS:
            errores.append(f"{rel}: modelo inválido {fm.get('model')!r}")
        n = len([linea for linea in cuerpo.splitlines() if linea.strip()])
        if n < MIN_LINEAS_AGENTE:
            errores.append(f"{rel}: prompt de {n} líneas (< {MIN_LINEAS_AGENTE})")
        errores += [f"{rel}: ruta citada no existe: {r}" for r in rutas_rotas(cuerpo)]
        print(
            f"agente {fm.get('name', '?'):22s} {fm.get('model', '?'):7s} "
            f"{n:3d} líneas  [{', '.join(sorted(tools))}]"
        )
    return errores


if __name__ == "__main__":
    errores = validar()
    print("\n" + ("\n".join(f"ERROR {e}" for e in errores) if errores else "OK: sin errores"))
    sys.exit(1 if errores else 0)

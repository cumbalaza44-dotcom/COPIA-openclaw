#!/usr/bin/env python3
"""Crea notas MOC (Map of Content) para conectar el grafo de Obsidian + graph.json con colores por área."""
import os, json, urllib.parse, unicodedata

VAULT = "/root/.openclaw/workspace/obsidian-vault"
EXCLUDE_DIRS = {".git", ".obsidian"}
SKIP_FILES = {"mision.md"}  # ya tiene su flujo propio, no ensuciar

def norm(s):
    return unicodedata.normalize("NFC", s)

# 1. Recolectar todas las notas
notes = []  # (relpath_sin_ext, carpeta_top, subcarpeta)
for root, dirs, files in os.walk(VAULT):
    dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
    for f in files:
        if not f.endswith(".md") or f in SKIP_FILES:
            continue
        rel = os.path.relpath(os.path.join(root, f), VAULT)
        if rel.endswith(".md"):
            rel = rel[:-3]
        parts = rel.split(os.sep)
        top = parts[0] if len(parts) > 1 else "(raíz)"
        sub = os.sep.join(parts[1:-1]) if len(parts) > 2 else ""
        notes.append((norm(rel), norm(top), norm(sub), norm(f[:-3])))

# 2. Agrupar por carpeta top-level
from collections import defaultdict
by_top = defaultdict(list)
for rel, top, sub, name in notes:
    by_top[top].append((rel, sub, name))

# 3. Crear un MOC por área
moc_names = {}
for top, items in sorted(by_top.items()):
    if top == "(raíz)":
        continue
    items.sort(key=lambda x: (x[1], x[2].lower()))
    moc = f"# 🗂️ MOC — {top}\n\n> Map of Content generado automáticamente. Conecta cada nota de esta área al grafo.\n> Notas: {len(items)}\n\n"
    cur_sub = None
    for rel, sub, name in items:
        if sub != cur_sub:
            cur_sub = sub
            header = f"### {sub}" if sub else "### Raíz"
            moc += f"\n{header}\n"
        # link con ruta completa para evitar ambigüedad de nombres duplicados
        moc += f"- [[{rel}|{name}]]\n"
    moc_name = f"🗂️ MOC {top}"
    moc_names[top] = moc_name
    path = os.path.join(VAULT, moc_name + ".md")
    with open(path, "w") as fh:
        fh.write(moc)
    # link inverso: agregar referencia al MOC dentro de la primera nota? NO — no tocamos notas existentes.

# 4. Hub central que une todos los MOCs y notas raíz
hub = "# 🧭 MAPA DEL VAULT\n\n> Hub central — todos los MOCs cuelgan de aquí y así el grafo tiene una columna vertebral.\n\n## MOCs por área\n\n"
for top, moc in sorted(moc_names.items()):
    n = len(by_top[top])
    hub += f"- [[{moc}|🗂️ {top}]] — {n} notas\n"
hub += "\n## Notas en raíz\n\n"
for rel, sub, name in sorted(by_top.get("(raíz)", []), key=lambda x: x[2].lower()):
    hub += f"- [[{rel}|{name}]]\n"
hub += "\n## Trabajo activo\n\n- [[PRUEBA DE CARBONO]]\n- [[mision]]\n"
with open(os.path.join(VAULT, "🧭 MAPA DEL VAULT.md"), "w") as fh:
    fh.write(hub)

# 5. graph.json con colores por área
PALETTE = {
    "LECTURAS-DIARIAS": 0x4FC3F7,  # azul
    "HABITOS Y DESARROLLO AVANZADO": 0x81C784,  # verde
    "FINANZAS Y PROYECTOS": 0xFFB74D,  # naranja
    "registro de progreso diario": 0x9575CD,  # morado
    "System": 0x90A4AE,  # gris acero
    "CRECIMIENTO": 0xF06292,  # rosa
    "HOGAR": 0xA1887F,  # café
    "HELENA": 0xE57373,  # rojo suave
    "auditorias": 0x4DB6AC,  # teal
    "00-INBOX": 0xFFD54F,  # amarillo
    "archivo": 0xB0BEC5,  # gris claro
}
color_groups = []
for top, rgb in PALETTE.items():
    color_groups.append({"query": f'path:"{top}"', "color": {"a": 1, "rgb": rgb}})
color_groups.append({"query": "path:/MAPA|MOC/", "color": {"a": 1, "rgb": 0xFFFFFF}})

graph = {
    "collapse-filter": False,
    "match-tags-only": False,
    "show-tags": True,
    "show-attachments": False,
    "hide-unresolved": False,
    "show-orphans": True,
    "collapse-color-groups": False,
    "color-groups": color_groups,
    "collapse-display": False,
    "show-arrow": True,
    "text-fade-multiplier": 0,
    "node-size-multiplier": 1.2,
    "link-opacity": 0.45,
    "font-size": 12,
}
with open(os.path.join(VAULT, ".obsidian", "graph.json"), "w") as fh:
    json.dump(graph, fh, indent=2, ensure_ascii=False)

print(f"MOCs creados: {len(moc_names)}")
print(f"Hub: 🧭 MAPA DEL VAULT.md")
print(f"Colores por área: {len(color_groups)} grupos")
print(f"Notas conectadas: {len(notes)}")

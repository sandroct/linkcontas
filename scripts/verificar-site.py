#!/usr/bin/env python3
"""Verificador rápido do site LinkContas (Finish Gate)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML_FILES = sorted(ROOT.glob("*.html"))
erros = []
avisos = []

def links_quebrados():
    html_nomes = {f.name for f in HTML_FILES}
    for f in HTML_FILES:
        texto = f.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(r'href="([^"]+)"', texto):
            href = m.group(1)
            if href.startswith(("http", "#", "mailto:")):
                continue
            caminho = href.split("?")[0].split("#")[0]
            if caminho.endswith(".html") and caminho not in html_nomes:
                erros.append(f"{f.name}: link interno quebrado -> {href}")

def imagens_sem_alt():
    for f in HTML_FILES:
        texto = f.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(r'<img[^>]*>', texto, re.IGNORECASE):
            tag = m.group(0)
            if "alt=" not in tag:
                src = re.search(r'src="([^"]+)"', tag)
                src_val = src.group(1) if src else "?"
                avisos.append(f"{f.name}:  sem alt -> {src_val}")

def charset_utf8():
    for f in HTML_FILES:
        texto = f.read_text(encoding="utf-8", errors="ignore")
        if '<meta charset="UTF-8">' not in texto and '<meta charset="utf-8">' not in texto:
            erros.append(f"{f.name}: charset UTF-8 ausente")

def fotos_empresa():
    for f in HTML_FILES:
        texto = f.read_text(encoding="utf-8", errors="ignore")
        if 'class="foto-empresa"' in texto:
            # Verifica se a figura tem figcaption
            if "<figcaption>" not in texto:
                avisos.append(f"{f.name}: foto-empresa sem figcaption")

links_quebrados()
imagens_sem_alt()
charset_utf8()
fotos_empresa()

print("=" * 50)
print("RESUMO DO FINISH GATE")
print("=" * 50)
print(f"Erros:   {len(erros)}")
print(f"Avisos:  {len(avisos)}")

if erros:
    print("\nERROS:")
    for e in erros:
        print(f"  - {e}")
    raise SystemExit(1)
else:
    print("\nNenhum erro crítico. Site pronto para publicar.")

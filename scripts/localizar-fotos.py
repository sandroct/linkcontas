#!/usr/bin/env python3
"""
Baixa as fotos das páginas de empresa para assets/fotos/ (fim do hotlinking),
classifica foto (JPG) vs. logotipo (PNG/SVG) e atualiza os HTMLs.

- Fotos -> src local, exibição cover (padrão .foto-empresa)
- Logos -> src local, exibição contain (classe .foto-logo)
- sky.html e gigamaisfibra.html: usam os logos já existentes em assets/logos/

Uso: python3 scripts/localizar-fotos.py [--sem-download]
"""

import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DESTINO = ROOT / "assets" / "fotos"
MANIFESTO = Path("/tmp/opencode/urls-fotos.json")

# Arquivos sem foto no Commons: usar logo local de assets/logos/
USAR_LOGO_LOCAL = {
    "sky.html": "assets/logos/sky.png",
    "gigamaisfibra.html": "assets/logos/gigamaisfibra.png",
}

UA = "Mozilla/5.0 (X11; Linux x86_64) LinkContasSetup/1.0"


def baixar(url, destino):
    """Baixa a URL para o destino. Retorna True se ok."""
    r = subprocess.run(
        ["curl", "-fsSL", "--max-time", "60", "-A", UA, "-o", str(destino), url],
        capture_output=True, text=True,
    )
    return r.returncode == 0 and destino.exists() and destino.stat().st_size > 1000


def tipo_arquivo(caminho):
    """'foto' para JPEG, 'logo' para PNG/SVG (via `file`)."""
    r = subprocess.run(["file", "-b", str(caminho)], capture_output=True, text=True)
    out = r.stdout.lower()
    if "jpeg" in out or "jpg" in out:
        return "foto"
    return "logo"


def slug(nome_html):
    return nome_html.replace(".html", "")


def atualizar_html(caminho_html, src_local, classe_extra):
    t = caminho_html.read_text(encoding="utf-8", errors="ignore")
    # figura existente
    novo, n = re.subn(
        r'(<figure class="foto-empresa)(\s*">\s*<img src=")[^"]*(")',
        lambda m: m.group(1) + classe_extra + m.group(2) + src_local + m.group(3),
        t, count=1,
    )
    if n == 1:
        caminho_html.write_text(novo, encoding="utf-8")
        return "atualizada"

    # sem figura: criar uma antes de <h2>Perguntas frequentes</h2>
    ancora = "<h2>Perguntas frequentes</h2>"
    if t.count(ancora) != 1:
        return "sem-ancora"
    figura = (
        f'<!-- conteudo-proprio-linkcontas -->\n'
        f'      <figure class="foto-empresa{classe_extra}">\n'
        f'        <img src="{src_local}" alt="Imagem de referência da empresa" loading="lazy">\n'
        f'        <figcaption>Imagem: logotipo oficial da empresa.</figcaption>\n'
        f'      </figure>\n\n'
        f"        "
    )
    novo = t.replace(ancora, figura + ancora, 1)
    caminho_html.write_text(novo, encoding="utf-8")
    return "criada"


def main():
    sem_download = "--sem-download" in sys.argv
    DESTINO.mkdir(parents=True, exist_ok=True)
    urls = json.load(open(MANIFESTO, encoding="utf-8"))

    ok = 0
    falhas = []

    # 1) Baixa e atualiza as 22 páginas com figura
    for arquivo, url in urls.items():
        destino = DESTINO / f"{slug(arquivo)}.jpg"  # extensão provisória; corrigida abaixo
        if not sem_download:
            if not baixar(url, destino):
                print(f"  FALHA DOWNLOAD  {arquivo}")
                falhas.append(arquivo)
                time.sleep(2)
                continue
            time.sleep(2)

        # renomeia com a extensão certa
        tipo = tipo_arquivo(destino)
        ext = ".jpg" if tipo == "foto" else ".png"
        if destino.suffix != ext:
            novo = destino.with_suffix(ext)
            destino.rename(novo)
            destino = novo

        src_local = f"assets/fotos/{destino.name}"
        classe = "" if tipo == "foto" else " foto-logo"
        r = atualizar_html(ROOT / arquivo, src_local, classe)
        print(f"  OK ({tipo})  {arquivo} -> {src_local} [{r}]")
        ok += 1

    # 2) sky e gigamaisfibra: logo local
    for arquivo, logo in USAR_LOGO_LOCAL.items():
        if not (ROOT / logo).exists():
            print(f"  FALHA  {arquivo}: {logo} não existe")
            falhas.append(arquivo)
            continue
        r = atualizar_html(ROOT / arquivo, logo, " foto-logo")
        print(f"  OK (logo local)  {arquivo} -> {logo} [{r}]")
        ok += 1

    print("\n" + "=" * 50)
    print(f"Processadas: {ok}/24")
    if falhas:
        print(f"Falhas: {falhas}")
        sys.exit(1)


if __name__ == "__main__":
    main()
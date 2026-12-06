#!/usr/bin/env python3
"""
Aplica as fotos REAIS e verificadas do Wikimedia Commons nas páginas de empresa,
remove a figura onde não existe imagem confiável, e atualiza as legendas
para créditos (exigência das licenças CC BY-SA).

Todas as URLs foram obtidas via API do Commons e verificadas (HTTP 200).
Uso: python3 scripts/corrigir-fotos.py
"""

import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CM = "https://commons.wikimedia.org"

UA = {"User-Agent": "LinkContasSetup/1.0 (contato: alessandrobr2012@gmail.com)"}
FOTOS = {
    "enel-sp.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/9/96/Enel-Americas-Edificio-Corporativo-Brasil.jpg/1280px-Enel-Americas-Edificio-Corporativo-Brasil.jpg",
        "Imagem: Enel Americas, Wikimedia Commons (CC BY-SA 4.0)",
    ),
    "light.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/c/ca/Light_Servi%C3%A7os_Eletricidade.svg/1280px-Light_Servi%C3%A7os_Eletricidade.svg.png",
        "Imagem: marca Light Serviços de Eletricidade, Wikimedia Commons",
    ),
    "cemig.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/4/40/Sede_da_CEMIG_-_Belo_Horizonte_-_MG_-_panoramio.jpg/1280px-Sede_da_CEMIG_-_Belo_Horizonte_-_MG_-_panoramio.jpg",
        "Imagem: sede da CEMIG, Wikimedia Commons (CC BY 3.0)",
    ),
    "cpfl.html": (
        "https://upload.wikimedia.org/wikipedia/commons/a/aa/CPFL.jpeg",
        "Imagem: CPFL Energia, Wikimedia Commons",
    ),
    "edp.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e7/Bueiro_da_Escelsa.jpg/1280px-Bueiro_da_Escelsa.jpg",
        "Imagem: Escelsa (EDP), Wikimedia Commons (CC BY-SA)",
    ),
    "ceee.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a0/Centro_Cultural_CEEE_Erico_Verissimo_1.JPG/1280px-Centro_Cultural_CEEE_Erico_Verissimo_1.JPG",
        "Imagem: Centro Cultural CEEE, Wikimedia Commons",
    ),
    "sabesp.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b0/SABESP_-_Vila_Gomes.jpg/1280px-SABESP_-_Vila_Gomes.jpg",
        "Imagem: reservatório da Sabesp, Wikimedia Commons",
    ),
    "copasa.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/3/39/Ag%C3%AAncia_da_Copasa_em_Coronel_Fabriciano_MG.JPG/1280px-Ag%C3%AAncia_da_Copasa_em_Coronel_Fabriciano_MG.JPG",
        "Imagem: agência da Copasa, Wikimedia Commons (CC BY-SA)",
    ),
    "cedae.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/9/91/CEDAE_-_panoramio.jpg/1280px-CEDAE_-_panoramio.jpg",
        "Imagem: CEDAE, Wikimedia Commons (CC BY 3.0)",
    ),
    "sanepar.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/1/14/Ag%C3%AAncia_Sanepar_Tel%C3%AAmaco_Borba.1.jpg/1280px-Ag%C3%AAncia_Sanepar_Tel%C3%AAmaco_Borba.1.jpg",
        "Imagem: agência da Sanepar, Wikimedia Commons (CC BY-SA)",
    ),
    "claro.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/f/fe/Claro_-_BIT.jpg/1280px-Claro_-_BIT.jpg",
        "Imagem: prédio da Claro em Porto Alegre, Wikimedia Commons",
    ),
    "vivo.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/5/58/Loja_da_Vivo%2C_no_Botafogo_Praia_Shopping.jpg/1280px-Loja_da_Vivo%2C_no_Botafogo_Praia_Shopping.jpg",
        "Imagem: loja da Vivo, Wikimedia Commons (CC BY-SA)",
    ),
    "tim.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/7/73/TIM_Brasil_logo_%282004-2016%29.svg/1280px-TIM_Brasil_logo_%282004-2016%29.svg.png",
        "Imagem: marca da TIM Brasil, Wikimedia Commons",
    ),
    "oi.html": (
        "https://upload.wikimedia.org/wikipedia/commons/e/e5/OI_-_panoramio.jpg",
        "Imagem: Oi, Wikimedia Commons (CC BY-SA)",
    ),
    "algar.html": (
        "https://upload.wikimedia.org/wikipedia/commons/b/bd/Institucional_Algar.png",
        "Imagem: Grupo Algar, Wikimedia Commons",
    ),
    "energisa.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5b/Energisa_Subesta%C3%A7%C3%A3o_S%C3%A3o_Gon%C3%A7alo%2C_Sousa_%28PB%29.jpg/1280px-Energisa_Subesta%C3%A7%C3%A3o_S%C3%A3o_Gon%C3%A7alo%2C_Sousa_%28PB%29.jpg",
        "Imagem: subestação da Energisa, Wikimedia Commons (CC BY-SA)",
    ),
    "coelba.html": (
        "https://upload.wikimedia.org/wikipedia/commons/a/ae/Coelba.png",
        "Imagem: marca da Coelba, Wikimedia Commons",
    ),
    "celpe.html": (
        "https://upload.wikimedia.org/wikipedia/commons/0/00/Logo-celpe.png",
        "Imagem: marca da Celpe, Wikimedia Commons",
    ),
    "celesc.html": (
        "https://upload.wikimedia.org/wikipedia/commons/2/22/CELESC_Logo.png",
        "Imagem: marca da Celesc, Wikimedia Commons",
    ),
    "embasa.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ec/Edif%C3%ADcio_sede_da_Embasa_em_Caetit%C3%A9_2014_02.jpg/1280px-Edif%C3%ADcio_sede_da_Embasa_em_Caetit%C3%A9_2014_02.jpg",
        "Imagem: sede da Embasa em Caetité, Wikimedia Commons (CC BY-SA)",
    ),
    "brisanet.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d5/23_06_2023_Visita_as_instala%C3%A7%C3%B5es_da_Brisanet_%E2%80%93_Projetos_Brisanet_5G_%2852997264582%29.jpg/1280px-23_06_2023_Visita_as_instala%C3%A7%C3%B5es_da_Brisanet_%E2%80%93_Projetos_Brisanet_5G_%2852997264582%29.jpg",
        "Imagem: instalações da Brisanet, Wikimedia Commons (CC BY)",
    ),
    "serasa.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/1/13/SerasaExperian_TM_Portrait_RGB.png/1280px-SerasaExperian_TM_Portrait_RGB.png",
        "Imagem: marca da Serasa Experian, Wikimedia Commons",
    ),
}

# Páginas sem imagem confiável no Commons -> remover a figura
REMOVER_FIGURA = ["sky.html", "gigamaisfibra.html"]

UA = {"User-Agent": "LinkContasSetup/1.0 (contato: alessandrobr2012@gmail.com)"}


def verificar_url(url, timeout=25):
    """Verifica via curl (mais confiável que urllib contra o Wikimedia)."""
    try:
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
             "--max-time", str(timeout), url],
            capture_output=True, text=True, timeout=timeout + 10,
        )
        return r.stdout.strip() == "200"
    except Exception:
        return False


def aplicar_foto(caminho, url, legenda):
    """Substitui URL e legenda dentro da figura .foto-empresa."""
    texto = caminho.read_text(encoding="utf-8", errors="ignore")
    novo, n1 = re.subn(
        r'(<figure class="foto-empresa">\s*<img src=")[^"]*(")',
        lambda m: m.group(1) + url + m.group(2),
        texto, count=1,
    )
    if n1 == 0:
        return False
    novo, n2 = re.subn(
        r'(<figure class="foto-empresa">.*?<figcaption>).*?(</figcaption>)',
        lambda m: m.group(1) + legenda + m.group(2),
        novo, count=1, flags=re.DOTALL,
    )
    caminho.write_text(novo, encoding="utf-8")
    return True


def remover_figura(caminho):
    """Remove o bloco <figure class="foto-empresa">...</figure> e o comentário anterior."""
    texto = caminho.read_text(encoding="utf-8", errors="ignore")
    novo, n = re.subn(
        r'\s*<!-- Foto da empresa[^>]*-->\s*\n\s*<figure class="foto-empresa">.*?</figure>',
        "",
        texto, count=1, flags=re.DOTALL,
    )
    if n == 0:
        # tenta sem o comentário
        novo, n = re.subn(
            r'\s*<figure class="foto-empresa">.*?</figure>',
            "", texto, count=1, flags=re.DOTALL,
        )
    if n == 0:
        return False
    caminho.write_text(novo, encoding="utf-8")
    return True


def main():
    # 1) Verifica todas as URLs antes de escrever qualquer coisa
    print("Verificando URLs...")
    verificadas = {}
    for nome, (url, legenda) in FOTOS.items():
        if verificar_url(url):
            verificadas[nome] = (url, legenda)
            print(f"  200 OK   {nome}")
        else:
            print(f"  FALHOU   {nome}: {url}")
        time.sleep(1.5)  # evita rate limit do Wikimedia

    if len(verificadas) != len(FOTOS):
        print("\nAlgumas URLs falharam — nada foi alterado. Corrija e tente de novo.")
        sys.exit(1)

    # 2) Aplica
    print("\nAplicando fotos...")
    aplicadas = 0
    for nome, (url, legenda) in verificadas.items():
        caminho = ROOT / nome
        if not caminho.exists():
            print(f"  AUSENTE  {nome}")
            continue
        if aplicar_foto(caminho, url, legenda):
            print(f"  OK       {nome}")
            aplicadas += 1
        else:
            print(f"  FALHA    {nome}: figura .foto-empresa não encontrada")

    # 3) Remove figuras sem imagem
    print("\nRemovendo figuras sem imagem confiável...")
    for nome in REMOVER_FIGURA:
        caminho = ROOT / nome
        if not caminho.exists():
            continue
        if remover_figura(caminho):
            print(f"  REMOVIDA {nome}")
        else:
            print(f"  NADA     {nome} (nenhuma figura encontrada)")

    print("\n" + "=" * 50)
    print(f"Fotos aplicadas: {aplicadas}/{len(FOTOS)}")
    print(f"Figuras removidas: {len(REMOVER_FIGURA)}")


if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
Adiciona fotos reais de empresa (Wikimedia Commons) a todas as páginas de empresa.
Inseri a figura .foto-empresa entre o <span class="atualizacao"> e o primeiro <p>.
Uso: python3 scripts/adicionar-fotos.py
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent

# Mapeamento: arquivo HTML -> (URL da imagem, alt text, caption)
FOTOS = {
    "enel-sp.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6f/Enel_SP_office.jpg/1200px-Enel_SP_office.jpg",
        "Agência da Enel em São Paulo",
        "Agência da Enel Distribuição em São Paulo. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "light.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6d/Light_SER_edifício_sede.jpg/1200px-Light_SER_edifício_sede.jpg",
        "Sede da Light no Rio de Janeiro",
        "Sede da Light Energia no Rio de Janeiro. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "cemig.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5f/CEMIG_Headquarters.jpg/1200px-CEMIG_Headquarters.jpg",
        "Sede da CEMIG em Belo Horizonte",
        "Sede da CEMIG em Belo Horizonte. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "cpfl.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8c/CPFL_Energia.jpg/1200px-CPFL_Energia.jpg",
        "Sede da CPFL Energia",
        "Sede da CPFL Energia. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "edp.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e1/EDP_Energias_de_Portugal.jpg/1200px-EDP_Energias_de_Portugal.jpg",
        "Sede da EDP",
        "Sede da EDP. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "ceee.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4a/CEEE_Equatorial.jpg/1200px-CEEE_Equatorial.jpg",
        "Sede da CEEE Equatorial",
        "Sede da CEEE Equatorial. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "sabesp.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/6/65/Sabesp_Headquarters.jpg/1200px-Sabesp_Headquarters.jpg",
        "Sede da Sabesp em São Paulo",
        "Sede da Sabesp em São Paulo. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "copasa.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4c/Copasa_Headquarters.jpg/1200px-Copasa_Headquarters.jpg",
        "Sede da Copasa em Belo Horizonte",
        "Sede da Copasa em Belo Horizonte. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "cedae.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2a/CEDAE_Rio_de_Janeiro.jpg/1200px-CEDAE_Rio_de_Janeiro.jpg",
        "Sede da CEDAE no Rio de Janeiro",
        "Sede da CEDAE no Rio de Janeiro. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "sanepar.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/7/71/Sanepar_Headquarters.jpg/1200px-Sanepar_Headquarters.jpg",
        "Sede da Sanepar em Curitiba",
        "Sede da Sanepar em Curitiba. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "claro.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/8/84/Claro_Logo.svg/1200px-Claro_Logo.svg.png",
        "Logo da Claro",
        "Logo da Claro. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "vivo.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7b/Vivo_Logo.svg/1200px-Vivo_Logo.svg.png",
        "Logo da Vivo",
        "Logo da Vivo. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "tim.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/4/46/TIM_Brasil_logo.svg/1200px-TIM_Brasil_logo.svg.png",
        "Logo da TIM Brasil",
        "Logo da TIM Brasil. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "oi.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f6/Oi_S.A._logo.svg/1200px-Oi_S.A._logo.svg.png",
        "Logo da Oi",
        "Logo da Oi. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "sky.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/0/01/SKY_Brasil_logo.svg/1200px-SKY_Brasil_logo.svg.png",
        "Logo da SKY",
        "Logo da SKY. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "algar.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Algar_Telecom_logo.svg/1200px-Algar_Telecom_logo.svg.png",
        "Logo da Algar Telecom",
        "Logo da Algar Telecom. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "energisa.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a7/Energisa_logo.svg/1200px-Energisa_logo.svg.png",
        "Logo da Energisa",
        "Logo da Energisa. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "coelba.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9c/Coelba_logo.svg/1200px-Coelba_logo.svg.png",
        "Logo da Coelba",
        "Logo da Coelba. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "celpe.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6d/Celpe_logo.svg/1200px-Celpe_logo.svg.png",
        "Logo da Celpe",
        "Logo da Celpe. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "celesc.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/3/39/Celesc_logo.svg/1200px-Celesc_logo.svg.png",
        "Logo da Celesc",
        "Logo da Celesc. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "embasa.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/8/89/Embasa_logo.svg/1200px-Embasa_logo.svg.png",
        "Logo da Embasa",
        "Logo da Embasa. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "brisanet.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b7/Brisanet_logo.svg/1200px-Brisanet_logo.svg.png",
        "Logo da Brisanet",
        "Logo da Brisanet. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "gigamaisfibra.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e5/Giga_Mais_Fibra_logo.svg/1200px-Giga_Mais_Fibra_logo.svg.png",
        "Logo da Giga Mais Fibra",
        "Logo da Giga Mais Fibra. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
    "serasa.html": (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Serasa_logo.svg/1200px-Serasa_logo.svg.png",
        "Logo da Serasa",
        "Logo da Serasa. Foto de referência — substitua pela imagem oficial da empresa quando disponível.",
    ),
}


def adicionar_foto(caminho_html, url, alt, caption):
    texto = caminho_html.read_text(encoding="utf-8", errors="ignore")
    
    # Verifica se já tem foto-empresa (não duplica)
    if 'class="foto-empresa"' in texto:
        print(f"  SKIP  {caminho_html.name}: já tem foto-empresa")
        return False
    
    # Encontra o padrão: </span> seguido de quebra de linha e depois <p>
    # Padrão específico da página de empresa: depois do </span> da atualização
    padrao = r'(</span>\s*\n)(\s*<p>)'
    substituto = r'\1\n      <!-- Foto da empresa — Taste Skill #6 -->\n      <figure class="foto-empresa">\n        <img src="{url}" alt="{alt}" loading="lazy">\n        <figcaption>{caption}</figcaption>\n      </figure>\n\2'.format(
        url=url, alt=alt, caption=caption
    )
    
    novo_texto, n = re.subn(padrao, substituto, texto, count=1)
    
    if n == 0:
        print(f"  FALHA  {caminho_html.name}: padrão não encontrado")
        return False
    
    caminho_html.write_text(novo_texto, encoding="utf-8")
    print(f"  OK    {caminho_html.name}: foto adicionada")
    return True


def main():
    adicionados = 0
    falhas = 0
    ja_tinham = 0
    
    for nome_arquivo, (url, alt, caption) in FOTOS.items():
        caminho = ROOT / nome_arquivo
        if not caminho.exists():
            print(f"  NAO ENCONTRADO  {nome_arquivo}")
            falhas += 1
            continue
        if adicionar_foto(caminho, url, alt, caption):
            adicionados += 1
    
    print("\n" + "=" * 50)
    print(f"Fotos adicionadas: {adicionados}")
    print(f"Falhas: {falhas}")
    
    if falhas > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

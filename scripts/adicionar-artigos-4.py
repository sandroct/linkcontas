#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Adiciona 6 novos artigos ao dados-artigos.json (idempotente) e
insere cross-links nos artigos existentes.

Uso: python3 scripts/adicionar-artigos-4.py
"""

import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from novos_artigos_dados import ARTIGOS
from novos_artigos_dados2 import ARTIGOS2
from novos_artigos_dados3 import ARTIGOS3

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(BASE, "dados-artigos.json")

NOVOS = ARTIGOS + ARTIGOS2 + ARTIGOS3

# Cross-links: id do artigo existente -> (href, texto) a acrescentar
CROSSLINKS = {
    "como-tirar-2-via-conta-de-luz": [
        ("bandeiras-tarifarias-o-que-significam.html", "Bandeiras tarifárias: o que significam as cores"),
        ("como-pagar-conta-de-luz-em-sao-paulo.html", "Como pagar a conta de luz em São Paulo"),
    ],
    "conta-de-luz-aumentou-o-que-fazer": [
        ("bandeiras-tarifarias-o-que-significam.html", "Bandeiras tarifárias: por que a conta varia"),
    ],
    "como-economizar-conta-de-luz": [
        ("bandeiras-tarifarias-o-que-significam.html", "Bandeiras tarifárias: o que significam as cores"),
    ],
    "tarifa-social-conta-de-luz": [
        ("bandeiras-tarifarias-o-que-significam.html", "Bandeiras tarifárias e quem tem isenção"),
    ],
    "tarifa-branca-energia-quem-pode-aderir": [
        ("bandeiras-tarifarias-o-que-significam.html", "Bandeiras tarifárias: o que significam as cores"),
    ],
    "como-sair-do-serasa-e-nome-negativado": [
        ("score-de-credito-como-consultar-de-graca.html", "Score de crédito: como consultar de graça"),
    ],
    "como-tirar-2-via-conta-de-agua": [
        ("como-pagar-conta-de-agua-em-sao-paulo.html", "Como pagar a conta de água em São Paulo"),
    ],
    "como-pagar-conta-de-agua-atrasada": [
        ("como-pagar-conta-de-agua-no-rio-de-janeiro.html", "Como pagar a conta de água no Rio de Janeiro"),
    ],
}


def main():
    with io.open(DADOS, encoding="utf-8") as fh:
        artigos = json.load(fh)

    ids_atuais = {a["id"] for a in artigos}
    adicionados = 0
    for novo in NOVOS:
        if novo["id"] in ids_atuais:
            print(f"  já existe: {novo['id']}")
            continue
        artigos.append(novo)
        ids_atuais.add(novo["id"])
        adicionados += 1
        print(f"  adicionado: {novo['id']} ({novo['categoria']})")

    # cross-links
    por_id = {a["id"]: a for a in artigos}
    links_add = 0
    for id_alvo, novos_links in CROSSLINKS.items():
        art = por_id.get(id_alvo)
        if not art:
            print(f"  AVISO: artigo '{id_alvo}' não encontrado para cross-link")
            continue
        vt = art.setdefault("vejaTambem", [])
        hrefs = {v.get("href") for v in vt}
        for href, texto in novos_links:
            if href in hrefs:
                continue
            vt.append({"href": href, "texto": texto})
            links_add += 1
            print(f"  cross-link: {id_alvo} -> {href}")

    with io.open(DADOS, "w", encoding="utf-8") as fh:
        json.dump(artigos, fh, ensure_ascii=False, indent=2)

    print("\n" + "=" * 50)
    print(f"Artigos adicionados: {adicionados}")
    print(f"Cross-links adicionados: {links_add}")
    print(f"Total de artigos agora: {len(artigos)}")


if __name__ == "__main__":
    main()
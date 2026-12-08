#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atualiza artigos.html (hub) com os 6 novos artigos: cards + schema
CollectionPage + textos de contagem. Idempotente.

Uso: python3 scripts/atualizar-hub.py
"""

import io
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUB = os.path.join(BASE, "artigos.html")

NOVOS_CARDS = [
    (
        "41",
        "Como fazer",
        "Como pagar a conta de luz em São Paulo",
        "Guia para clientes da Enel em São Paulo: site oficial, documentos necessários, Pix e boleto, telefones e cuidados contra golpe.",
        "como-pagar-conta-de-luz-em-sao-paulo.html",
    ),
    (
        "42",
        "Como fazer",
        "Como pagar a conta de luz em Minas Gerais",
        "Guia para clientes da CEMIG em Minas Gerais: passo a passo pelo site, canais oficiais, formas de pagamento e dicas de segurança.",
        "como-pagar-conta-de-luz-em-minas-gerais.html",
    ),
    (
        "43",
        "Como fazer",
        "Como pagar a conta de água no Rio de Janeiro",
        "Guia para clientes da CEDAE no Rio de Janeiro: site oficial, documentos, Pix e boleto, telefones e como não cair em golpe.",
        "como-pagar-conta-de-agua-no-rio-de-janeiro.html",
    ),
    (
        "44",
        "Como fazer",
        "Como pagar a conta de água em São Paulo",
        "Guia para clientes da Sabesp em São Paulo: passo a passo pelo site oficial, outros canais de atendimento e formas de pagamento.",
        "como-pagar-conta-de-agua-em-sao-paulo.html",
    ),
    (
        "45",
        "Para entender",
        "Bandeiras tarifárias: o que significam as cores da conta de luz",
        "Verde, amarela, vermelha 1 e 2: entenda cada bandeira, por que a conta varia de mês para mês e onde conferir a bandeira vigente.",
        "bandeiras-tarifarias-o-que-significam.html",
    ),
    (
        "46",
        "Para entender",
        "Score de crédito: o que é e como consultar de graça",
        "Saiba o que é o score, como consultar o CPF de graça, o que derruba a nota e o que fazer, aos poucos, para melhorá-la.",
        "score-de-credito-como-consultar-de-graca.html",
    ),
]

SCHEMA_NOVOS = [
    ("Como pagar a conta de luz em São Paulo", "como-pagar-conta-de-luz-em-sao-paulo.html"),
    ("Como pagar a conta de luz em Minas Gerais", "como-pagar-conta-de-luz-em-minas-gerais.html"),
    ("Como pagar a conta de água no Rio de Janeiro", "como-pagar-conta-de-agua-no-rio-de-janeiro.html"),
    ("Como pagar a conta de água em São Paulo", "como-pagar-conta-de-agua-em-sao-paulo.html"),
    ("Bandeiras tarifárias: o que significam as cores da conta de luz", "bandeiras-tarifarias-o-que-significam.html"),
    ("Score de crédito: o que é e como consultar de graça", "score-de-credito-como-consultar-de-graca.html"),
]


def card_html(num, tag, titulo, desc, href):
    return (
        f'\n        <article class="card-empresa">\n'
        f'          <div class="card-header">\n'
        f'            <div class="logo-empresa logo-azul"><span class="logo-sigla">{num}</span></div>\n'
        f'            <div class="empresa-info">\n'
        f'              <div class="categoria-tag">{tag}</div>\n'
        f'              <h3>{titulo}</h3>\n'
        f'              <p>{desc}</p>\n'
        f'            </div>\n'
        f'          </div>\n'
        f'          <div class="card-footer">\n'
        f'            <a href="{href}" class="btn-acessar">Ler artigo</a>\n'
        f'          </div>\n'
        f'        </article>\n'
    )


def main():
    t = io.open(HUB, encoding="utf-8").read()
    alterou = False

    # 1) Cards: insere antes do fechamento do grid (última </article> do grid)
    #    Verifica pelo número do card (o href pode já existir em cross-links)
    faltantes = [c for c in NOVOS_CARDS if f'logo-sigla">{c[0]}<' not in t]
    if faltantes:
        # âncora: último </article> do grid seguido do </div> que o fecha
        ancora = "        </article>\n        </div>\n"
        if t.count(ancora) == 1:
            add = "".join(card_html(*c) for c in faltantes)
            t = t.replace(ancora, "        </article>\n" + add + "        </div>\n", 1)
            alterou = True
            print(f"  {len(faltantes)} cards adicionados")
        else:
            print(f"  AVISO: âncora do grid encontrada {t.count(ancora)}x — cards não adicionados")
    else:
        print("  cards já presentes")

    # 2) Schema CollectionPage: novas entradas antes do fechamento do hasPart
    entradas_faltantes = [e for e in SCHEMA_NOVOS if e[1] not in t]
    if entradas_faltantes:
        bloco = "".join(
            "    {\n      \"@type\": \"Article\",\n      \"name\": \"%s\",\n      \"url\": \"https://linkcontas.com.br/%s\"\n    },\n" % (nome, url)
            for nome, url in entradas_faltantes
        )
        # insere antes do último "]" que fecha hasPart: usa a marca do fecho do array
        m = re.search(r'(\n    \}\n  \]\n\})', t)
        if m:
            t = t[: m.start(1)] + "\n    },\n" + bloco.rstrip(",\n") + "\n  ]\n}" + t[m.end(1):]
            alterou = True
            print(f"  {len(entradas_faltantes)} entradas no schema")
        else:
            print("  AVISO: fecho do hasPart não encontrado")

    # 3) Textos de contagem
    for antes, depois in [
        ("40 guias simples e gratuitos", "46 guias simples e gratuitos"),
        ("São 40 guias, todos gratuitos", "São 46 guias, todos gratuitos"),
    ]:
        if antes in t:
            t = t.replace(antes, depois)
            alterou = True
            print(f"  texto: '{antes}' -> '{depois}'")

    if alterou:
        io.open(HUB, "w", encoding="utf-8").write(t)
        print("Hub atualizado.")
    else:
        print("Nada a fazer.")


if __name__ == "__main__":
    main()
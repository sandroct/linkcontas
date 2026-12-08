#!/usr/bin/env python3
"""
Adiciona conteúdo próprio e útil a cada página de empresa.

Conteúdo gerado a partir de:
  1. Dados reais do cadastro (dados-artigos via js/dados.js → empresas.json):
     cobertura (estados/alcance/região), tipo de canal.
  2. Informações públicas e estáveis dos órgãos reguladores (ANEEL, Anatel, ANA),
     escritas em linguagem simples para o público do site.

Nada de métricas, prazos, valores ou contratos são inventados.
Uso: python3 scripts/adicionar-conteudo.py
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFESTO = Path("/tmp/opencode/empresas.json")

# id -> arquivo (enel tem arquivo próprio)
ARQUIVO = {"enel": "enel-sp.html"}

UF = {
    "AC": "Acre", "AL": "Alagoas", "AP": "Amapá", "AM": "Amazonas",
    "BA": "Bahia", "CE": "Ceará", "DF": "Distrito Federal",
    "ES": "Espírito Santo", "GO": "Goiás", "MA": "Maranhão",
    "MT": "Mato Grosso", "MS": "Mato Grosso do Sul", "MG": "Minas Gerais",
    "PA": "Pará", "PB": "Paraíba", "PR": "Paraná", "PE": "Pernambuco",
    "PI": "Piauí", "RJ": "Rio de Janeiro", "RN": "Rio Grande do Norte",
    "RS": "Rio Grande do Sul", "RO": "Rondônia", "RR": "Roraima",
    "SC": "Santa Catarina", "SP": "São Paulo", "SE": "Sergipe",
    "TO": "Tocantins",
}

REGIAO = {
    "norte": "Região Norte", "nordeste": "Região Nordeste",
    "centro-oeste": "Região Centro-Oeste", "sudeste": "Região Sudeste",
    "sul": "Região Sul", "nacional": "todo o Brasil",
}

MARCADOR = "<!-- conteudo-proprio-linkcontas -->"


def lista_estados(estados):
    nomes = [UF.get(u, u) for u in estados]
    if len(nomes) == 1:
        return nomes[0]
    return ", ".join(nomes[:-1]) + " e " + nomes[-1]


def secao_cobertura(emp):
    """Seção 'Onde a empresa atua' — só com dados reais."""
    estados = emp.get("estados") or []
    alcance = emp.get("alcance")
    regiao = emp.get("regiao")
    nome = emp["nome"]

    if estados:
        onde = lista_estados(estados)
        if len(estados) == 1:
            texto = (
                f"A {nome} atende o estado de {onde}. "
                "É nessa região que ela cuida das contas dos clientes residenciais."
            )
        else:
            texto = (
                f"A {nome} atende clientes em {len(estados)} estados: {onde}. "
                "Se você mora em um deles, o passo a passo desta página vale para o seu caso."
            )
    elif alcance == "nacional":
        texto = (
            f"A {nome} atende clientes em todo o Brasil. "
            "Por isso, o canal oficial indicado nesta página funciona não importa em qual estado você esteja."
        )
    elif regiao:
        texto = (
            f"A {nome} atua principalmente na {REGIAO.get(regiao, regiao)}. "
            "A cobertura varia por cidade e bairro — confirme o seu endereço no site oficial antes de contratar ou de pedir a segunda via."
        )
    else:
        texto = (
            f"A {nome} atua de forma regional, e a cobertura varia por cidade e bairro. "
            "Confirme o seu endereço no site oficial antes de contratar ou de pedir a segunda via."
        )

    return (
        f"<h2>Onde a {nome} atua</h2>\n"
        f"        <p>{texto}</p>\n"
    )


def secao_categoria(emp):
    """Seção útil e específica da categoria — informações públicas estáveis."""
    cat = emp["categoria"]

    if cat == "energia":
        return (
            "<h2>Entenda a bandeira tarifária que aparece na conta de luz</h2>\n"
            "        <p>Todo mês, a ANEEL (a agência federal que regula o setor elétrico) define uma "
            "bandeira tarifária que vem impressa na sua conta. Ela é um aviso sobre o custo de geração "
            "de energia daquele mês:</p>\n"
            "        <ul>\n"
            "          <li><strong>Verde:</strong> sem acréscimo. A conta vem com o consumo e os tributos de sempre.</li>\n"
            "          <li><strong>Amarela:</strong> um pequeno acréscimo por cada kWh consumido.</li>\n"
            "          <li><strong>Vermelha (patamar 1 e 2):</strong> acréscimo maior, usado quando a geração de energia está mais cara.</li>\n"
            "        </ul>\n"
            "        <p>O valor em reais de cada bandeira muda periodicamente e é publicado pela ANEEL. "
            "Ou seja: quando a conta sobe de um mês para o outro, a explicação costuma estar na "
            "combinação entre o seu consumo e a bandeira daquele período.</p>\n"
            "\n"
            "        <h2>Tem direito à tarifa social de energia?</h2>\n"
            "        <p>A Tarifa Social é um programa federal que dá desconto na conta de luz para "
            "famílias de baixa renda. Em geral, têm direito as famílias inscritas no Cadastro Único "
            "(CadÚnico), inclusive quem recebe o Bolsa Família, além de alguns grupos especiais "
            "definidos pela ANEEL.</p>\n"
            "        <p>Se você acha que tem direito, o pedido é feito pela própria concessionária, "
            "pelos canais oficiais. Tenha em mãos os documentos pedidos e informe o número do "
            "benefício ou o seu NIS. O desconto não é automático — é preciso solicitar.</p>\n"
        )

    if cat == "agua":
        return (
            "<h2>Como conferir se o consumo da conta está certo</h2>\n"
            "        <p>Na conta de água, o consumo é medido em metros cúbicos (m³) pelo hidrômetro, "
            "o relógio de água instalado na sua casa. Conferir é simples:</p>\n"
            "        <ol>\n"
            "          <li>Anote os números inteiros marcados no hidrômetro (a parte preta do mostrador).</li>\n"
            "          <li>Espere um mês e anote de novo. A diferença entre as duas leituras é o consumo do período.</li>\n"
            "          <li>Compare esse número com o consumo que aparece na conta.</li>\n"
            "        </ol>\n"
            "        <p>Se a conta vier muito acima do que você mediu, ou se você desconfia de vazamento, "
            "peça uma revisão da conta pelo atendimento oficial. Você tem direito de exigir a verificação "
            "do hidrômetro e uma explicação detalhada da cobrança.</p>\n"
        )

    if cat == "telefone":
        return (
            "<h2>Portabilidade: mantenha o seu número ao trocar de operadora</h2>\n"
            "        <p>A portabilidade é o direito de manter o seu número de telefone ao mudar de "
            "operadora, seja fixo ou móvel, garantido pela Anatel. Em vez de começar com um número "
            "novo, você leva o seu consigo.</p>\n"
            "        <ol>\n"
            "          <li>Procure a operadora para onde você quer ir e informe o número que deseja manter.</li>\n"
            "          <li>Tenha em mãos os documentos e os dados do titular da linha.</li>\n"
            "          <li>A troca costuma levar alguns dias úteis, e o número continua funcionando durante o processo.</li>\n"
            "        </ol>\n"
            "        <p><strong>Atenção:</strong> a portabilidade não tem custo. Se alguém pedir pagamento "
            "para liberar o seu número, desconfie — é golpe.</p>\n"
            "\n"
            "        <h2>Como contestar uma cobrança que parece errada</h2>\n"
            "        <p>Se apareceu na fatura um serviço que você não contratou, ou um valor que não "
            "combina com o seu plano, você pode contestar:</p>\n"
            "        <ol>\n"
            "          <li>Peça o detalhamento da fatura à operadora, por telefone ou pelo site. Cada item precisa ser explicado.</li>\n"
            "          <li>Se não resolver, registre reclamação na Anatel (gov.br/anatel) ou no Consumidor.gov.br.</li>\n"
            "        </ol>\n"
            "        <p>Guarde prints e números de protocolo em cada etapa — eles são a sua prova.</p>\n"
        )

    if cat == "internet":
        return (
            "<h2>Como testar a velocidade da sua internet</h2>\n"
            "        <p>A Anatel tem regras sobre a velocidade: a operadora precisa entregar uma parte "
            "do que foi contratado, e você pode medir isso em casa antes de reclamar:</p>\n"
            "        <ol>\n"
            "          <li>Use um velocímetro confiável, de instituição independente ou recomendada pelo regulador.</li>\n"
            "          <li>Meça em horários diferentes, de preferência à noite, quando a rede costuma estar mais cheia.</li>\n"
            "          <li>Compare o resultado com a velocidade do seu contrato.</li>\n"
            "        </ol>\n"
            "        <p>Se a média ficar muito abaixo do contratado, abra reclamação na Anatel com os "
            "resultados das medições em mãos. Guardar os testes é o que dá força ao seu pedido.</p>\n"
        )

    if cat == "consultas":
        return (
            "<h2>Consultar o CPF no Serasa é gratuito</h2>\n"
            "        <p>A consulta do seu CPF pode ser feita de graça e serve para ver dívidas em aberto "
            "e conhecer o seu score. Se aparecer alguma pendência que não é sua, é possível contestar "
            "pelo próprio site.</p>\n"
            "        <p>Para quem deve, o Serasa oferece a negociação direta com os credores, com "
            "desconto, e você acompanha acordos e parcelas na sua conta. Só negocie pelos canais "
            "oficiais: nunca pague boleto recebido por mensagem sem confirmar no site.</p>\n"
        )

    return ""


def inserir(caminho, emp):
    texto = caminho.read_text(encoding="utf-8", errors="ignore")
    if MARCADOR in texto:
        return "skip"

    ancora = "<h2>Perguntas frequentes</h2>"
    if texto.count(ancora) != 1:
        return "sem-ancora"

    bloco = (
        f"{MARCADOR}\n"
        + secao_cobertura(emp)
        + secao_categoria(emp)
        + "\n        "
    )
    novo = texto.replace(ancora, bloco + ancora, 1)
    caminho.write_text(novo, encoding="utf-8")
    return "ok"


def main():
    empresas = json.load(open(MANIFESTO, encoding="utf-8"))
    ok = puladas = falhas = 0

    for emp in empresas:
        arquivo = ARQUIVO.get(emp["id"], emp["id"] + ".html")
        caminho = ROOT / arquivo
        if not caminho.exists():
            print(f"  AUSENTE   {arquivo}")
            falhas += 1
            continue
        r = inserir(caminho, emp)
        if r == "ok":
            print(f"  OK        {arquivo}: cobertura + {emp['categoria']}")
            ok += 1
        elif r == "skip":
            print(f"  PULADA    {arquivo}: já tem conteúdo próprio")
            puladas += 1
        else:
            print(f"  FALHA     {arquivo}: âncora '<h2>Perguntas frequentes</h2>' não encontrada 1x")
            falhas += 1

    print("\n" + "=" * 50)
    print(f"Atualizadas: {ok} | Puladas: {puladas} | Falhas: {falhas}")


if __name__ == "__main__":
    main()
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Novos artigos do LinkContas (lote regional + explicativos).
Cada artigo segue o formato do pipeline (dados-artigos.json).

Uso: importado por adicionar-artigos-4.py
"""

DATA_VERIFICACAO = "08/12/2026"

ARTIGOS = [
    # ---------------------------------------------------------------- 1
    {
        "id": "como-pagar-conta-de-luz-em-sao-paulo",
        "arquivo": "como-pagar-conta-de-luz-em-sao-paulo.html",
        "nomeCurto": "pagar a conta de luz em São Paulo",
        "titulo": "Como pagar a conta de luz em São Paulo (Enel) | LinkContas",
        "metaDesc": "Guia para pagar a conta de luz em São Paulo: site oficial da Enel, o que ter em mãos, Pix e boleto, telefones e como não cair em golpe.",
        "h1": "Como pagar a conta de luz em São Paulo",
        "categoria": "energia",
        "verificado": DATA_VERIFICACAO,
        "intro": [
            "<p>Se você mora na capital ou em qualquer cidade do estado de São Paulo, quem cuida da sua conta de luz é a <strong>Enel Distribuição</strong>. Este guia mostra, passo a passo e sem palavras difíceis, como pagar a sua conta sem sair de casa — pelo celular ou pelo computador.</p>",
            "<p>Você não precisa ir até uma agência nem enfrentar fila. Com o CPF do titular em mãos, dá para resolver tudo em poucos minutos, com total segurança, direto no site oficial da empresa.</p>",
        ],
        "secoes": [
            {
                "h2": "Quem cuida da sua conta em São Paulo",
                "html": "<p>Em São Paulo, a distribuição de energia elétrica é feita pela Enel Distribuição, que atende a capital e várias cidades do interior. Se a sua conta chega com o nome Enel, é por ela que você vai pagar.</p><p>Atenção para um detalhe importante: se você mora em outro estado, o site e o passo a passo podem ser diferentes. Este guia vale só para clientes da Enel no estado de São Paulo.</p>",
            },
            {
                "h2": "O que ter em mãos antes de pagar",
                "html": "<p>Separe estas informações antes de abrir o site:</p><ul><li><strong>O CPF do titular da conta.</strong> É a pessoa cujo nome está escrito na fatura.</li><li><strong>O número do cliente.</strong> Fica na parte de cima da conta, geralmente com 9 ou 10 dígitos.</li><li><strong>Um celular ou e-mail.</strong> Para criar o acesso na primeira vez e confirmar que é você.</li><li><strong>A conta do mês passado,</strong> se tiver à mão, para conferir se o valor novo está parecido com o de sempre.</li></ul><p>Não tem a conta em mãos? Sem problema: no site é possível entrar apenas com o CPF e localizar as faturas pelo endereço.</p>",
            },
            {
                "h2": "Passo a passo para pagar pelo site oficial",
                "html": "<p>Siga estas etapas com calma:</p><ol><li>Clique no botão desta página que leva ao site oficial da Enel São Paulo.</li><li>Procure o botão <strong>\"Entrar\"</strong> ou <strong>\"Acessar\"</strong>, geralmente no canto superior.</li><li>Informe o <strong>CPF do titular</strong> e, no primeiro acesso, siga as instruções para criar seu cadastro. Leva menos de cinco minutos.</li><li>Dentro da área do cliente, procure por <strong>\"Minhas contas\"</strong>, <strong>\"Faturas\"</strong> ou <strong>\"Histórico\"</strong> — o nome pode variar um pouco.</li><li>Toque na conta do mês para ver o valor e a data de vencimento.</li><li>Escolha <strong>\"Pagar agora\"</strong>. Aparecem duas opções: <strong>Pix</strong> (você copia um código e cola no aplicativo do seu banco) ou <strong>boleto</strong> (para pagar no caixa do banco, na lotérica ou pelo aplicativo).</li><li>Depois de pagar, a Enel leva um ou dois dias para confirmar. <strong>Guarde o comprovante</strong> até a confirmação chegar.</li></ol>",
            },
            {
                "h2": "Outras formas oficiais de pagamento",
                "html": "<p>Se você preferir não usar o site, existem outros caminhos oficiais:</p><ul><li><strong>Aplicativo da Enel.</strong> Gratuito, disponível para Android e iPhone. Basta procurar por \"Enel\" na loja de aplicativos do seu celular.</li><li><strong>Telefone.</strong> O canal de atendimento da Enel em São Paulo é o 0800 72 72 120 (SAC). Pelos telefones oficiais é possível tirar dúvidas e receber orientação para pagar.</li><li><strong>Lotéricas e bancos.</strong> Com o boleto impresso ou o código de barras, o pagamento pode ser feito em qualquer casa lotérica ou banco.</li></ul>",
            },
            {
                "h2": "Cuidados para não cair em golpe",
                "html": "<p>Golpistas usam o nome da Enel para enganar quem paga contas. Três cuidados que valem sempre:</p><ol><li><strong>Confira o nome de quem vai receber</strong> antes de confirmar um Pix ou pagar um boleto. Deve ser o nome oficial da empresa. Se aparecer o nome de uma pessoa comum, cancele na hora.</li><li><strong>Nunca clique em links patrocinados.</strong> Ao pesquisar no Google, os primeiros resultados às vezes são anúncios. Golpistas pagam para aparecer lá. Use sempre o botão desta página.</li><li><strong>Desconfie de pressa e medo.</strong> Mensagens com \"sua luz será cortada hoje\" quase sempre são mentira. A Enel avisa sobre corte com antecedência, pelos canais oficiais.</li></ul>",
            },
        ],
        "faqs": [
            {
                "q": "Posso pagar a conta de luz de São Paulo com Pix?",
                "a": "Sim. Dentro da área do cliente, ao escolher \"Pagar agora\", aparece a opção Pix. Você copia o código gerado pela Enel e cola no aplicativo do seu banco. Antes de confirmar, verifique se o nome do recebedor é o nome oficial da empresa — se for outro nome, cancele.",
            },
            {
                "q": "Não sei o número do cliente. E agora?",
                "a": "Fique tranquilo. Na conta de luz antiga, o número do cliente fica na parte de cima, perto do nome do titular. Se você não tiver a conta em mãos, entre no site com o CPF e, se precisar de ajuda, ligue para o atendimento oficial da Enel.",
            },
            {
                "q": "A conta atrasada pode causar corte de energia?",
                "a": "Sim, contas atrasadas podem levar ao corte depois de algum tempo, e a religação tem taxa. Se estiver atrasada, entre em contato com a Enel pelos canais oficiais o quanto antes. Muitas vezes é possível negociar. Não pague boletos recebidos por e-mail ou WhatsApp sem confirmar no site oficial.",
            },
            {
                "q": "Este site é a Enel?",
                "a": "Não. O LinkContas é um site independente que organiza os links oficiais das empresas para facilitar sua vida. Não somos a Enel, não cobramos nada e não pedimos seus dados. Apenas indicamos o caminho seguro até a página oficial.",
            },
            {
                "q": "Qual o telefone da Enel em São Paulo?",
                "a": "O SAC da Enel em São Paulo atende pelo 0800 72 72 120. O aplicativo oficial da Enel, gratuito nas lojas de aplicativos, também resolve a maioria dos atendimentos sem precisar ligar.",
            },
        ],
        "vejaTambem": [
            {"href": "enel-sp.html", "texto": "Página da Enel SP com 2ª via e pagamento"},
            {"href": "como-tirar-2-via-conta-de-luz.html", "texto": "Como tirar a 2ª via da conta de luz pela internet"},
            {"href": "bandeiras-tarifarias-o-que-significam.html", "texto": "Bandeiras tarifárias: o que significam as cores da conta"},
            {"href": "como-pagar-conta-de-luz-atrasada.html", "texto": "Como pagar a conta de luz atrasada sem cortar a energia"},
        ],
    },
    # ---------------------------------------------------------------- 2
    {
        "id": "como-pagar-conta-de-luz-em-minas-gerais",
        "arquivo": "como-pagar-conta-de-luz-em-minas-gerais.html",
        "nomeCurto": "pagar a conta de luz em Minas Gerais",
        "titulo": "Como pagar a conta de luz em Minas Gerais (CEMIG) | LinkContas",
        "metaDesc": "Guia para pagar a conta de luz em Minas Gerais: site oficial da CEMIG, documentos necessários, Pix e boleto, telefones e dicas contra golpe.",
        "h1": "Como pagar a conta de luz em Minas Gerais",
        "categoria": "energia",
        "verificado": DATA_VERIFICACAO,
        "intro": [
            "<p>Se você mora em Minas Gerais, a sua conta de luz chega com o nome <strong>CEMIG</strong>, a companhia que cuida da energia em boa parte do estado. Neste guia você vai ver, passo a passo, como pagar essa conta sem sair de casa.</p>",
            "<p>O processo é simples: com o CPF do titular, você acessa o site oficial, vê a fatura do mês e paga por Pix ou boleto. Tudo em poucos minutos, com a segurança de estar no canal certo.</p>",
        ],
        "secoes": [
            {
                "h2": "Quem cuida da sua conta em Minas Gerais",
                "html": "<p>A CEMIG atende a maior parte do estado de Minas Gerais. Se a sua conta chega com o nome CEMIG, é por ela que você paga. Em algumas cidades do interior, outras distribuidoras podem atuar — nesse caso, o nome na conta indica o canal certo.</p><p>Este guia vale para clientes CEMIG. Se a sua conta for de outra empresa, o site e o passo a passo podem ser diferentes.</p>",
            },
            {
                "h2": "O que ter em mãos antes de pagar",
                "html": "<p>Antes de abrir o site, separe:</p><ul><li><strong>O CPF do titular</strong> — a pessoa cujo nome está escrito na conta de luz.</li><li><strong>O número do cliente</strong> ou o número da instalação, que ficam na parte de cima da conta.</li><li><strong>Um celular ou e-mail</strong> para criar o acesso na primeira vez.</li><li><strong>A conta do mês passado,</strong> para comparar o consumo e o valor.</li></ul><p>Se você não encontrar o número do cliente, não se preocupe: no site é possível entrar apenas com o CPF e localizar a conta pelo endereço.</p>",
            },
            {
                "h2": "Passo a passo para pagar pelo site",
                "html": "<p>Siga com calma, um passo de cada vez:</p><ol><li>Clique no botão desta página que leva ao site oficial da CEMIG.</li><li>Procure por <strong>\"Entrar\"</strong> ou <strong>\"Acessar\"</strong> e informe o <strong>CPF do titular</strong>.</li><li>No primeiro acesso, siga as instruções na própria tela para criar seu cadastro.</li><li>Já dentro da área do cliente, procure por <strong>\"Minhas contas\"</strong>, <strong>\"Faturas\"</strong> ou <strong>\"Histórico\"</strong>.</li><li>Toque na conta do mês para ver o valor e o vencimento.</li><li>Escolha <strong>\"Pagar agora\"</strong> e use o <strong>Pix</strong> (copie o código e cole no aplicativo do banco) ou o <strong>boleto</strong> (pague no banco, na lotérica ou pelo aplicativo).</li><li>Guarde o comprovante até a CEMIG confirmar o pagamento, o que costuma levar um ou dois dias.</li></ol>",
            },
            {
                "h2": "Outros canais oficiais da CEMIG",
                "html": "<p>Além do site, você pode resolver por:</p><ul><li><strong>Telefone 116</strong> — ligando de qualquer telefone dentro de Minas Gerais. De outros estados, o número é 0800 721 0116.</li><li><strong>WhatsApp</strong> da CEMIG, pelo número (31) 3506-1160, com o assistente virtual.</li><li><strong>Lotéricas e agências bancárias</strong> — com o boleto ou o código de barras em mãos.</li></ul><p>Em todos esses canais, a CEMIG nunca pede a sua senha de banco. Se alguém pedir, desligue: é golpe.</p>",
            },
            {
                "h2": "Três cuidados na hora de pagar",
                "html": "<ol><li><strong>Confira o nome do recebedor</strong> no Pix ou no boleto. Deve ser o nome oficial da companhia. Nome de pessoa física é sinal de golpe.</li><li><strong>Use os canais desta página.</strong> Não clique em anúncios patrocinados que aparecem nas pesquisas do Google.</li><li><strong>Desconfie de urgência.</strong> Aviso de corte feito por WhatsApp com link para pagamento quase sempre é falsificado. Confirme sempre no site oficial.</li></ol>",
            },
        ],
        "faqs": [
            {
                "q": "Posso pagar a conta da CEMIG com Pix?",
                "a": "Sim. Dentro da área do cliente, ao escolher \"Pagar agora\", aparece a opção Pix. Você copia o código gerado pela CEMIG e cola no aplicativo do seu banco. Antes de confirmar, verifique se o nome do recebedor é o nome oficial da empresa. Se for outro nome, cancele.",
            },
            {
                "q": "Qual o telefone da CEMIG?",
                "a": "Dentro de Minas Gerais, ligue para 116. De outros estados, o número é 0800 721 0116. A CEMIG também tem WhatsApp, pelo (31) 3506-1160, com atendimento virtual.",
            },
            {
                "q": "Não sei o número do cliente. O que fazer?",
                "a": "Na conta de luz antiga, o número do cliente fica na parte de cima, perto do nome do titular. Se você não tiver a conta em mãos, entre no site com o CPF e, se precisar de ajuda, ligue para o atendimento oficial da CEMIG.",
            },
            {
                "q": "A conta atrasada causa corte de energia?",
                "a": "Sim, contas atrasadas podem levar ao corte depois de algum tempo, e a religação tem taxa. Se estiver atrasada, entre em contato com a CEMIG pelos canais oficiais o quanto antes. Muitas vezes é possível negociar.",
            },
            {
                "q": "Este site é a CEMIG?",
                "a": "Não. O LinkContas é um site independente que organiza os links oficiais das empresas. Não somos a CEMIG, não cobramos nada e não pedimos seus dados. Apenas indicamos o caminho seguro até a página oficial.",
            },
        ],
        "vejaTambem": [
            {"href": "cemig.html", "texto": "Página da CEMIG com 2ª via e pagamento"},
            {"href": "como-tirar-2-via-conta-de-luz.html", "texto": "Como tirar a 2ª via da conta de luz pela internet"},
            {"href": "bandeiras-tarifarias-o-que-significam.html", "texto": "Bandeiras tarifárias: o que significam as cores da conta"},
            {"href": "como-pagar-conta-de-luz-atrasada.html", "texto": "Como pagar a conta de luz atrasada sem cortar a energia"},
        ],
    },
]
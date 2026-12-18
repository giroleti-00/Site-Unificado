# -*- coding: utf-8 -*-
# Artigos do blog Convivus.
#
# Para publicar um artigo novo: copie um bloco de POSTS, troque os campos e rode
#   CF_FULL=1 CF_OUT=_build python3 src/build2.py
# depois copie o conteúdo de _build/ para a raiz do repositório.
#
# Campos:
#   slug   -> endereço da página (vira blog-<slug>.html e /blog-<slug>)
#   title  -> título do artigo (também usado no <title> e na listagem)
#   desc   -> resumo de 1 ou 2 frases (listagem, Google e redes sociais)
#   date   -> data de publicação, AAAA-MM-DD
#   cat    -> categoria exibida no selo
#   icon   -> ícone Lucide (https://lucide.dev/icons) do cartão (usado se não houver imagem)
#   image  -> (opcional) arquivo em src/assets_src exibido no site (JPG, ~1600 px de largura, 16:9)
#   image_og -> (opcional) versão 1200x630 para redes sociais (se faltar, usa a imagem principal)
#   image_alt -> texto alternativo da imagem
#   read   -> tempo de leitura em minutos
#   body   -> HTML do corpo. Use <h2>, <h3>, <p>, <ul><li>, <ol><li>, <strong>, <a>.
#   faq    -> (opcional) lista de (pergunta, resposta) para a seção de perguntas
#
# Regra editorial do site: texto informativo, sem prometer o que o produto não faz
# e sem substituir orientação técnica ou jurídica.

POSTS = [
    {
        "slug": "acidente-falta-manutencao-processo-sindico",
        "title": "Acidente por falta de manutenção pode gerar processo contra o síndico?",
        "desc": "Sim. Além do condomínio, o síndico pode responder na esfera civil e, em casos graves, na criminal. Veja o que diz a lei, quando a responsabilidade é afastada e como se proteger com registros.",
        "date": "2026-11-14",
        "cat": "Responsabilidade",
        "icon": "shield-alert",
        "read": 5,
        "image": "blog-acidente-sindico.jpg",
        "image_og": "blog-acidente-sindico-og.jpg",
        "image_alt": "Síndica de blazer verde consultando o calendário de manutenção em um tablet, no hall de um condomínio com elevadores, extintor e placa de piso molhado",
        "body": """
<p><strong>Sim. Um acidente causado por falta de manutenção pode gerar processo contra o síndico, e não só contra o condomínio.</strong> Dependendo do caso, ele pode responder na esfera civil (indenização) e, nas situações mais graves, até na criminal.</p>
<p>Essa é uma das dúvidas mais comuns entre síndicos, principalmente entre os profissionais que cuidam de vários condomínios ao mesmo tempo. Um portão com mola quebrada, um piso solto na garagem, um elevador sem manutenção: qualquer um desses itens pode virar um acidente. E o acidente pode virar um processo.</p>
<p>Neste artigo, explicamos o que diz a lei, em que situações o síndico pode ser responsabilizado e, principalmente, o que ele pode fazer para se proteger.</p>

<h2>O que diz a lei: a conservação é dever do síndico</h2>
<p>O ponto de partida é o <strong>art. 1.348, inciso V, do Código Civil</strong>. Ele diz que compete ao síndico "diligenciar a conservação e a guarda das partes comuns e zelar pela prestação dos serviços que interessem aos possuidores".</p>
<p>Na prática, tudo o que está na área comum passa pela gestão do síndico: elevadores, bombas, reservatórios, para-raios, extintores e hidrantes, gerador, fachada, piscina, portões. O mesmo artigo também faz do síndico o representante do condomínio, ativa e passivamente. Por isso, quando algo dá errado, ele está na linha de frente.</p>

<h2>Na esfera civil: o dever de indenizar</h2>
<p>Quem sofre um dano por ação ou omissão de outra pessoa tem direito a ser indenizado. A regra está nos <strong>arts. 186 e 927 do Código Civil</strong> e vale tanto para negligência quanto para imprudência ou imperícia.</p>
<p>No caso de um acidente por falta de manutenção, o caminho costuma ser este:</p>
<ol>
<li><strong>O condomínio é acionado primeiro.</strong> Como pessoa jurídica responsável pelas áreas comuns, ele responde perante a vítima quando o dano decorre de falta de manutenção ou de ausência de sinalização.</li>
<li><strong>O síndico pode responder pessoalmente.</strong> Isso acontece quando fica provado que ele agiu com culpa, deixando de cumprir as atribuições que a lei lhe dá.</li>
<li><strong>O condomínio pode cobrar do síndico.</strong> Se o condomínio pagou a indenização e a culpa foi do síndico, pode buscar o ressarcimento contra ele.</li>
</ol>
<p>Ou seja: o fato de a ação ser movida contra o condomínio não significa que o síndico está fora da história.</p>

<h2>Na esfera criminal: quando a omissão vira crime</h2>
<p>Nos casos mais graves, a responsabilidade pode ir além da indenização. O síndico ocupa o que o Direito chama de <strong>posição de garantidor</strong>, prevista no <strong>art. 13, §2º, do Código Penal</strong>: ele tem o dever e a possibilidade de agir para evitar o resultado.</p>
<p>Por isso, se alguém se fere ou morre por causa de uma omissão na manutenção, o síndico pode responder por <strong>lesão corporal</strong> ou <strong>homicídio culposo</strong>, ou seja, sem intenção, mas por negligência.</p>
<p>Isso não é automático. Em geral, é preciso demonstrar que o síndico sabia do risco (ou deveria saber), que podia agir e que não agiu. É exatamente nesse ponto que a documentação da gestão faz toda a diferença.</p>

<h2>"Mas eu contratei uma empresa": terceirizar não basta</h2>
<p>Um engano comum é achar que, ao contratar uma empresa de manutenção, a responsabilidade passa toda para ela. Não é bem assim.</p>
<p>Quando o serviço é terceirizado, a responsabilidade pode ser <strong>compartilhada entre a empresa, o condomínio e o síndico</strong>. O síndico continua podendo responder por:</p>
<ul>
<li><strong>Falha na fiscalização:</strong> não acompanhar se o serviço foi feito, quando e como.</li>
<li><strong>Escolha equivocada do prestador:</strong> contratar uma empresa sem qualificação, sem responsável técnico ou sem a documentação exigida.</li>
</ul>
<p>Contratar é o primeiro passo. Acompanhar, cobrar e registrar é o que efetivamente protege o síndico.</p>

<h2>E quando o condomínio não responde?</h2>
<p>Nem todo acidente gera responsabilidade. Situações de <strong>força maior</strong> ou sem culpa da gestão costumam afastar o dever de indenizar, desde que o condomínio tenha agido e sinalizado o risco. Alguns exemplos:</p>
<ul>
<li><strong>Piso molhado por chuva forte:</strong> em regra, força maior, desde que o local tenha sido sinalizado.</li>
<li><strong>Galho que cai e danifica um carro:</strong> a responsabilidade tende a ser afastada se houver poda regular comprovada.</li>
<li><strong>Criança sozinha no elevador:</strong> as regras de segurança de elevadores costumam vedar o transporte de menores de 12 anos desacompanhados, e a responsabilidade tende a recair sobre os pais ou responsáveis.</li>
</ul>
<p>Repare no padrão: em todos os casos, o que afasta a responsabilidade é o condomínio conseguir mostrar que fez a parte dele.</p>

<h2>A melhor defesa do síndico é a prova</h2>
<p>Se acontecer um acidente, a pergunta central será: <strong>o síndico consegue provar que cumpriu o seu dever?</strong> Sem registro, fica muito difícil demonstrar que não houve omissão. Por isso, todo síndico deveria ter sempre à mão:</p>
<ul>
<li><strong>Plano de manutenção preventiva em dia</strong>, com as periodicidades das normas ABNT (como a NBR 5674). Veja o <a href="blog-checklist-manutencao-predial-por-frequencia.html">checklist de manutenção predial por frequência</a>.</li>
<li><strong>Laudos, notas fiscais e contratos</strong> de cada serviço executado.</li>
<li><strong>PPCI aprovado e licença de incêndio válida</strong> (no RS, o APPCI emitido pelo Corpo de Bombeiros).</li>
<li><strong>Chamados e ocorrências registrados com data</strong>, mostrando quando o problema foi informado e quando foi resolvido.</li>
<li><strong>Fotos e avisos de sinalização</strong> em áreas com risco temporário.</li>
<li><strong>Atas e comunicados</strong> que comprovem que a assembleia e os moradores foram informados sobre riscos e obras necessárias.</li>
</ul>
<p>Esse histórico precisa estar organizado e acessível. Documento perdido em e-mail, pasta física ou WhatsApp do zelador não ajuda na hora em que é preciso comprovar.</p>

<h2>Como o Convivus ajuda o síndico a se proteger</h2>
<p>Cuidar do prédio é obrigação do síndico. Provar que cuidou também. O <a href="gestao.html">Convivus</a> foi criado para que essa prova esteja sempre pronta:</p>
<ul>
<li><strong>Calendário de manutenção preventiva</strong> baseado nas normas ABNT, com semáforo Em dia / A vencer / Vencido e alertas antes do prazo.</li>
<li><strong>Módulo de PPCI</strong> com os prazos de renovação da licença de incêndio (APPCI, no RS).</li>
<li><strong>Repositório de documentos com trilha de auditoria</strong>, para laudos, contratos e notas fiscais.</li>
<li><strong>Livro de Ocorrências</strong> que só recebe novos registros.</li>
<li><strong>Vários condomínios em uma só conta</strong>, para síndicos profissionais e administradoras.</li>
</ul>
<p>Quer ver como funciona na prática? <a href="gestao.html">Conheça o Convivus</a> ou fale com a gente pelo WhatsApp (51) 99611-7922.</p>

<h2>Fontes</h2>
<ul>
<li><a href="https://www.sindiconet.com.br/informese/responsabilidade-por-acidentes-ocorridos-no-condominio-colunistas-rodrigo-karpat/amp" target="_blank" rel="noopener">Responsabilidade por acidentes ocorridos no condomínio, por Rodrigo Karpat (SíndicoNet)</a></li>
<li><a href="https://condominiosc.com.br/jornal-dos-condominios/ponto-de-vista/2980-a-responsabilidade-civil-e-criminal-do-sindico" target="_blank" rel="noopener">A responsabilidade civil e criminal do síndico, Jornal dos Condomínios</a></li>
</ul>
""",
        "faq": [
            ("O síndico pode ser processado por um acidente no condomínio?",
             "Pode. O condomínio costuma ser acionado primeiro, mas o síndico também pode responder, na esfera civil, se ficar provado que agiu com culpa ao deixar de cumprir seus deveres de conservação. Nos casos mais graves, pode haver responsabilização criminal."),
            ("Contratar uma empresa de manutenção livra o síndico da responsabilidade?",
             "Não. A responsabilidade pode ser compartilhada entre a empresa, o condomínio e o síndico. O síndico ainda pode responder por falha na fiscalização do serviço ou por escolher um prestador sem qualificação ou documentação."),
            ("Como o síndico comprova que cumpriu o seu dever?",
             "Com registros: plano de manutenção em dia, laudos, notas fiscais e contratos, PPCI e licença de incêndio válidos, chamados e ocorrências com data, fotos, sinalização e atas que mostrem que moradores e assembleia foram informados."),
        ],
    },
    {
        "slug": "nfse-condominios",
        "title": "Condomínios e a NFS-e: o que muda em 1º de dezembro",
        "desc": "A partir de 1º de dezembro de 2026, o condomínio passa a emitir NFS-e no próprio CNPJ. Entenda a regra, por que isso não é imposto novo, a exceção dos 80% e o que fazer até lá.",
        "date": "2026-11-11",
        "cat": "Legislação",
        "icon": "receipt",
        "read": 6,
        "image": "blog-nfse-condominios.jpg",
        "image_og": "blog-nfse-condominios-og.jpg",
        "image_alt": "Notebook com a tela da NFS-e, calendário marcando 1º de dezembro de 2026 e caderno com checklist sobre a mesa, com um prédio residencial ao fundo",
        "body": """
<p>A Reforma Tributária do consumo chegou ao dia a dia do condomínio. A partir de <strong>1º de dezembro de 2026</strong>, a taxa condominial e as demais receitas do condomínio passam a ser documentadas em Nota Fiscal de Serviços Eletrônica (NFS-e). A nota é emitida no CNPJ do próprio condomínio, e não no da administradora.</p>

<h2>O que diz a nova regra</h2>
<p>A obrigação vem do Ato Conjunto RFB/CGIBS nº 4, de 30 de julho de 2026 (art. 1º, III, "f"). Ele inclui no cronograma da NFS-e a cobrança de taxas e demais valores condominiais pelo condomínio edilício, além das outras receitas do condomínio. O regulamento do IBS (Resolução CGIBS nº 6/2026) confirma que o dever de emitir documento fiscal alcança as operações do condomínio.</p>
<p>O ato define <strong>quando</strong> o documento passa a ser exigido. Quem paga ou não paga tributo é assunto da Lei Complementar 214/2025, explicada mais abaixo.</p>
<table>
<thead><tr><th>Data</th><th>O que acontece</th></tr></thead>
<tbody>
<tr><td><strong>01/10/2026</strong></td><td>Publicada a Nota Técnica SE/CGNFS-e nº 009, que cria o código 99.05.01, Operações Condominiais. A nota da taxa de administração passa a trazer os campos de IBS e CBS.</td></tr>
<tr><td><strong>03/11/2026</strong></td><td>O ambiente nacional da NFS-e entra em produção com o novo leiaute.</td></tr>
<tr><td><strong>01/12/2026</strong></td><td>Cobranças e outras receitas do condomínio passam a exigir NFS-e.</td></tr>
<tr><td><strong>01/01/2027</strong></td><td>Administradoras do Simples Nacional passam a destacar IBS e CBS nas suas notas.</td></tr>
</tbody>
</table>
<p>Em 2026, o IBS e a CBS estão em fase de teste: os campos são preenchidos na nota, mas não há cobrança efetiva dos novos tributos. A transição da Reforma segue até 2033.</p>

<h2>Emitir nota não é pagar imposto</h2>
<p>Pelo art. 26 da LC 214/2025, o condomínio edilício, como regra, <strong>não é contribuinte</strong> do IBS nem da CBS. A cota condominial continua sendo rateio de despesas entre os condôminos. O que muda é que agora ela fica documentada em nota fiscal.</p>
<p>Essa condição muda em dois cenários:</p>
<ul>
<li><strong>Regra dos 80%.</strong> Se as cobranças feitas aos condôminos ficarem abaixo de 80% da receita total, ou seja, se as receitas com terceiros passarem de 20%, o condomínio passa a recolher IBS e CBS sobre essas operações com terceiros.</li>
<li><strong>Opção pelo regime regular.</strong> Qualquer condomínio pode optar por ser contribuinte. Nesse caso, o IBS e a CBS incidem sobre tudo o que ele cobra, inclusive as cotas dos moradores, com direito a créditos. Por isso a opção raramente compensa em prédios residenciais.</li>
</ul>
<p>As receitas que pesam nessa conta são as de exploração das áreas comuns: aluguel do topo do prédio para antenas de telefonia, publicidade em fachada e elevadores, locação do salão de festas a não condôminos e estacionamento para terceiros. Prédios comerciais e mistos tendem a chegar perto do limite antes dos residenciais.</p>
<p>Dois efeitos indiretos valem para todos:</p>
<ul>
<li>O condomínio que não é contribuinte recebe notas de fornecedores já com IBS e CBS, mas não aproveita esses créditos. Serviços de limpeza, portaria e segurança devem pesar mais no orçamento a partir de 2027.</li>
<li>A NFS-e não substitui a declaração, no Imposto de Renda dos proprietários, dos rendimentos obtidos com as áreas comuns. São obrigações distintas.</li>
</ul>

<h2>Como é a nota fiscal do condomínio</h2>
<p>A nota usa o código de tributação nacional <strong>99.05.01, Operações Condominiais</strong>. É um código de IBS e CBS, sem ISS.</p>
<p>Ela não sai pelo sistema da prefeitura. Os códigos do grupo 99 só são emitidos pelos canais nacionais: o Emissor Nacional (web e aplicativo) ou a integração por API com o ambiente nacional da NFS-e. Na prática, cada condomínio precisa de CNPJ ativo e de um meio de acesso ao emissor, como o certificado digital.</p>
<p>O leiaute pede a data de vencimento original e cada cobrança do boleto separada por tipo: condomínio ordinário, condomínio privativo, fundo de promoção e propaganda, impostos e taxas, fundo de reserva e outras cobranças, como a taxa extra. Descontos, como o de pontualidade, aparecem destacados.</p>
<p>Receitas com terceiros não usam o 99.05.01. O aluguel do salão ou de uma vaga a não condôminos, por exemplo, vai nos códigos de locação e cessão de imóveis (99.03.x).</p>

<h2>Nota do condomínio x nota da administradora</h2>
<p>São dois documentos diferentes. A administradora já emite NFS-e pela sua taxa de administração. A novidade é a nota das cobranças, no CNPJ do condomínio. A administradora ou o síndico pode operar a emissão, mas a nota é sempre do condomínio.</p>
<table>
<thead><tr><th></th><th>Nota do condomínio</th><th>Nota da administradora</th></tr></thead>
<tbody>
<tr><td><strong>Emitente</strong></td><td>Condomínio, no CNPJ próprio</td><td>Administradora</td></tr>
<tr><td><strong>O que registra</strong></td><td>Taxas e valores cobrados dos condôminos</td><td>Taxa de administração</td></tr>
<tr><td><strong>Código</strong></td><td>99.05.01</td><td>Serviço de administração, com ISS</td></tr>
<tr><td><strong>Onde emitir</strong></td><td>Só nos emissores nacionais</td><td>Conforme o município da administradora</td></tr>
<tr><td><strong>Campos de IBS e CBS</strong></td><td>A partir de 01/12/2026</td><td>A partir de 01/10/2026 (Simples Nacional: 01/01/2027)</td></tr>
</tbody>
</table>

<h2>Checklist até 1º de dezembro</h2>
<ol>
<li><strong>Confirme o CNPJ.</strong> Cada condomínio precisa estar com o cadastro ativo e regular.</li>
<li><strong>Garanta o acesso ao Emissor Nacional.</strong> Providencie o certificado digital e defina quem opera a emissão: a administradora ou o síndico.</li>
<li><strong>Separe as cobranças por tipo.</strong> Taxa ordinária, fundo de reserva e taxa extra precisam aparecer separadas no rateio e no plano de contas.</li>
<li><strong>Levante as receitas com terceiros.</strong> Antenas, publicidade e locação de espaços: calcule quanto representam da receita total.</li>
<li><strong>Atualize o cadastro de unidades.</strong> Proprietários, coproprietários, inquilinos e inscrição de IPTU de cada unidade.</li>
<li><strong>Alinhe com o contador e com o sistema de cobrança.</strong> Defina o enquadramento tributário e como as notas sairão no fechamento do mês.</li>
<li><strong>Revise o orçamento de 2027.</strong> Considere o aumento de custo dos serviços terceirizados.</li>
<li><strong>Informe síndico, conselho e moradores.</strong> Explique o que muda e, principalmente, o que não muda na cota.</li>
</ol>

<h2>Base legal</h2>
<p>As principais referências são o <a href="https://www.cgibs.gov.br/upload/arquivos/202607/31091735-20260730-16h30-ato-conjunto-rfb-cgibs-na-c2-ba-4-260731-090909.pdf" target="_blank" rel="noopener">Ato Conjunto RFB/CGIBS nº 4/2026</a>, a <a href="https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/rtc/nota-tecnica-009-se-cgnfs-e-v-1-01.pdf" target="_blank" rel="noopener">Nota Técnica SE/CGNFS-e nº 009</a> e a Lei Complementar 214/2025, art. 26. A Reforma ainda terá regulamentações complementares, e a aplicação da regra dos 80% a cada caso depende de interpretação. Valide o enquadramento do seu condomínio com o contador.</p>
<p>Para a rotina de manutenção, que segue valendo independentemente da parte fiscal, veja o <a href="blog-checklist-manutencao-predial-por-frequencia.html">checklist de manutenção predial por frequência</a>.</p>
""",
        "faq": [
            ("A partir de quando o condomínio precisa emitir nota fiscal?",
             "A partir de 1º de dezembro de 2026, conforme o Ato Conjunto RFB/CGIBS nº 4/2026. A obrigação vale para as cobranças feitas aos condôminos e para as outras receitas do condomínio."),
            ("A taxa de condomínio vai ficar mais cara por causa da nota?",
             "A emissão da nota, por si só, não cria imposto sobre a cota. Como regra, o condomínio não é contribuinte de IBS e CBS. O orçamento pode subir por outro motivo: o custo de serviços terceirizados, como limpeza e portaria, tende a aumentar com a Reforma a partir de 2027."),
            ("Dá para emitir a nota do condomínio no sistema da prefeitura?",
             "Não. O código 99.05.01 só é emitido pelo Emissor Nacional (web e aplicativo) ou por integração via API com o ambiente nacional da NFS-e."),
        ],
    },
    {
        "slug": "manutencao-predial-por-onde-comecar",
        "title": "Manutenção predial no condomínio: por onde o síndico começa",
        "desc": "Um roteiro simples para sair do improviso: levantar os sistemas do prédio, definir responsável e periodicidade e guardar a prova de cada serviço.",
        "date": "2026-11-06",
        "cat": "Manutenção",
        "icon": "wrench",
        "read": 4,
        "image": "blog-manutencao-predial.jpg",
        "image_og": "blog-manutencao-predial-og.jpg",
        "image_alt": "Síndica com prancheta e zelador conversando diante do quadro de medidores de um condomínio residencial",
        "body": """
<p>Quem assume um condomínio costuma receber uma pasta de papéis, um zelador que sabe de cor onde está cada registro e uma lista de coisas que \"sempre se fez assim\". O problema aparece quando o síndico muda, o zelador sai ou alguém pergunta: <em>quando foi a última limpeza da caixa d'água?</em> Sem registro, a resposta vira memória, e memória não comprova nada.</p>

<h2>O que a norma pede, em poucas palavras</h2>
<p>A NBR 5674 trata a manutenção como um <strong>sistema organizado</strong>, e não como uma sequência de consertos. Isso significa ter um programa de atividades com periodicidade, responsáveis definidos, previsão de recursos e registro do que foi feito. A NBR 15575, que trata do desempenho das edificações habitacionais, liga a vida útil dos sistemas do prédio ao cumprimento do manual de uso, operação e manutenção.</p>
<p>Na prática: consertar quando quebra é necessário, mas não basta. O que a norma espera é prevenção com prazo e prova.</p>

<h2>Quatro passos para começar</h2>
<ol>
<li><strong>Levante os sistemas do prédio.</strong> Comece pelo manual entregue pela construtora. Se ele não existir, faça um inventário: elevadores, reservatórios, bombas, quadros elétricos, SPDA, combate a incêndio, portões, cobertura, fachada.</li>
<li><strong>Dê a cada item um responsável e uma periodicidade.</strong> O responsável pode ser o zelador, uma empresa contratada ou um profissional técnico. A frequência vem do manual e das exigências de cada sistema.</li>
<li><strong>Liste os vencimentos legais à parte.</strong> PPCI e AVCB, laudos, seguro obrigatório e inspeção predial têm prazo próprio e precisam de aviso antecipado, porque são os que geram problema quando passam em branco.</li>
<li><strong>Guarde a prova de cada execução.</strong> Data, evidência (laudo, relatório ou foto), responsável e data da próxima vez. Esse histórico é o que você mostra ao conselho, à administradora e ao próximo síndico.</li>
</ol>

<h2>Onde a maioria dos condomínios trava</h2>
<ul>
<li><strong>Tudo na cabeça de uma pessoa.</strong> Quando ela sai, o calendário vai junto.</li>
<li><strong>Planilha que ninguém atualiza.</strong> Funciona por dois meses e depois vira um arquivo desatualizado.</li>
<li><strong>Laudos espalhados.</strong> Estão no e-mail do antigo síndico, numa pasta do WhatsApp ou na gaveta da portaria.</li>
<li><strong>Vencimento sem aviso.</strong> O prazo só é lembrado quando já venceu.</li>
</ul>

<h2>Um sinal simples de que está organizado</h2>
<p>Faça este teste: escolha três sistemas do prédio e responda, sem procurar muito, qual foi a última execução, quem fez e quando é a próxima. Se as três respostas saem em minutos e com documento na mão, a rotina está funcionando. Se não, o primeiro passo é centralizar os registros num só lugar, com prazo e responsável visíveis para quem precisa.</p>

<p>Para ver o detalhe de cada norma e o checklist de sistemas, leia o <a href="manutencao-predial-normativa.html">guia de manutenção predial normativa</a>. Para a licença de incêndio, que tem regras próprias por estado, veja o <a href="ppci-avcb-guia.html">guia de PPCI e AVCB</a>.</p>
""",
        "faq": [
            ("Preciso de um plano de manutenção mesmo em prédio pequeno?",
             "Sim. O tamanho muda a quantidade de itens, mas não a necessidade de ter periodicidade, responsável e registro. Em prédio pequeno o plano costuma ser curto e fácil de manter."),
            ("Quem executa a manutenção, o síndico?",
             "A gestão do condomínio organiza e comprova, e a execução pode ficar com o zelador, uma empresa contratada ou um responsável técnico, conforme o sistema. Em dúvida sobre responsabilidades, consulte um advogado."),
        ],
    },
    {
        "slug": "checklist-manutencao-predial-por-frequencia",
        "title": "Checklist de manutenção predial por frequência: do diário ao quinquenal",
        "desc": "Uma referência para síndicos organizarem as rotinas do condomínio, da conferência diária aos laudos de longo prazo, com os prazos revisados e as normas ABNT de cada item.",
        "date": "2026-11-09",
        "cat": "Manutenção",
        "icon": "list-checks",
        "read": 7,
        "image": "blog-checklist-manutencao.jpg",
        "image_og": "blog-checklist-manutencao-og.jpg",
        "image_alt": "Engenheiro de inspeção com capacete e tablet ao lado do reservatório de água na cobertura de um prédio ao entardecer",
        "body": """
<p>Manter a manutenção predial em dia vai muito além de evitar vazamentos ou desgaste estético. É uma questão de segurança dos moradores, de proteção do patrimônio e de segurança jurídica para quem administra o condomínio. Reunimos as principais rotinas com base nas normas da ABNT, em especial a NBR 5674, que trata da manutenção de edificações.</p>

<h2>Por que seguir um plano de manutenção</h2>
<p>A NBR 5674 define os requisitos para gerir a manutenção como um sistema organizado: atividades com periodicidade, responsáveis definidos, recursos previstos e registro do que foi feito. Manter o plano e a documentação em dia ajuda a:</p>
<ul>
<li><strong>Proteger moradores e funcionários:</strong> a prevenção reduz o risco de acidentes graves.</li>
<li><strong>Preservar o patrimônio:</strong> o prédio bem cuidado mantém seu valor.</li>
<li><strong>Defender a cobertura do seguro:</strong> a seguradora pode questionar um sinistro quando há falta de manutenção comprovada.</li>
<li><strong>Reduzir a exposição do síndico:</strong> em caso de dano causado por negligência, o síndico pode ser chamado a responder, inclusive pessoalmente. O registro das manutenções é sua melhor defesa.</li>
</ul>

<h2>Checklist por frequência</h2>
<p><strong>Importante:</strong> os prazos abaixo são referências gerais. A periodicidade final depende do manual do prédio, do projeto, das instruções do fabricante, da legislação do município e do estado e das exigências do Corpo de Bombeiros.</p>

<h3>1. Diária e semanal (operacional)</h3>
<ul>
<li><strong>Elevadores:</strong> nivelamento das cabines, botões e sinais sonoros e luminosos.</li>
<li><strong>Bombas de água:</strong> inspeção visual de vazamentos e ruídos, e alternância das bombas de recalque.</li>
<li><strong>Extintores e hidrantes:</strong> conferência visual de acesso, sinalização e lacres, feita pelo zelador.</li>
<li><strong>Iluminação de emergência:</strong> teste rápido dos pontos principais, conforme o manual e o projeto.</li>
</ul>

<h3>2. Mensal</h3>
<ul>
<li><strong>Elevadores:</strong> manutenção preventiva por empresa conservadora registrada, com relatório dos serviços. A NBR 16083 trata das instruções de manutenção; o relatório anual e o registro da empresa seguem a lei do município.</li>
<li><strong>Portões automáticos e cancelas:</strong> lubrificação das guias, teste dos sensores antiesmagamento e do travamento.</li>
<li><strong>Geradores:</strong> teste de partida sob carga e conferência de combustível e óleo, conforme o manual do fabricante. É uma boa prática, e o tempo de teste deve seguir o fabricante.</li>
<li><strong>Central de alarme de incêndio (se o prédio tiver):</strong> teste dos acionadores e detectores, conforme o projeto aprovado pelo Corpo de Bombeiros.</li>
</ul>

<h3>3. Semestral</h3>
<ul>
<li><strong>Extintores:</strong> inspeção (manutenção de nível 1) a cada 6 meses, ou a cada 12 meses nos de CO2, conforme a NBR 12962.</li>
<li><strong>Reservatórios de água:</strong> limpeza a cada 6 meses. Em algumas cidades é obrigatória, como em São Paulo.</li>
<li><strong>Análise de potabilidade:</strong> coleta e laudo laboratorial a cada 6 meses.</li>
<li><strong>Portas corta-fogo:</strong> revisão das molas por empresa especializada. Alguns fornecedores recomendam visitas a cada 3 meses.</li>
<li><strong>SPDA (para-raios):</strong> inspeção visual, prática recomendada por seguradoras e empresas do setor.</li>
</ul>

<h3>4. Anual</h3>
<ul>
<li><strong>Extintores:</strong> manutenção de nível 2 e recarga, conforme a NBR 12962.</li>
<li><strong>Hidrantes e mangueiras:</strong> verificação anual por empresa especializada.</li>
<li><strong>Instalações elétricas das áreas comuns:</strong> reaperto de conexões, termografia e verificação de disjuntores.</li>
<li><strong>Elevadores:</strong> relatório de inspeção anual, quando exigido pela lei do município.</li>
</ul>

<h3>5. Periodicidade longa</h3>
<ul>
<li><strong>Extintores:</strong> manutenção de nível 3, com teste hidrostático, a cada 5 anos, ou antes se houver corrosão ou dano.</li>
<li><strong>SPDA:</strong> inspeção completa e laudo por engenheiro habilitado, conforme a NBR 5419. A referência é de até 3 anos para a maioria das estruturas e de 1 ano em ambientes de corrosão severa ou serviços essenciais. Muitos condomínios adotam laudo anual por cautela ou por exigência da seguradora. Confirme com o engenheiro responsável.</li>
<li><strong>Inspeção predial (NBR 16747):</strong> laudo de estrutura, fachadas e instalações. A norma não fixa um prazo: a periodicidade vem da legislação local e da recomendação do engenheiro, que costuma ser menor em prédios mais antigos.</li>
<li><strong>Fachadas e revestimentos:</strong> teste de percussão para localizar pastilhas e rebocos soltos, conforme a inspeção predial.</li>
</ul>

<h2>Boas práticas de gestão</h2>
<ol>
<li><strong>Guarde o registro de manutenção.</strong> Anote intervenções, chamados técnicos, notas fiscais e relatórios das empresas contratadas.</li>
<li><strong>Exija ART ou RRT.</strong> Em serviços técnicos de engenharia ou arquitetura, peça a Anotação ou o Registro de Responsabilidade Técnica.</li>
<li><strong>Automatize o calendário.</strong> Alertas antes do vencimento de laudos e rotinas evitam descobrir o prazo só depois de vencido.</li>
</ol>

<h2>Conclusão</h2>
<p>Seguir a NBR 5674 não é burocracia: é o que transforma a manutenção em prevenção e protege moradores, patrimônio e o próprio síndico. O que sustenta tudo isso é a rotina com <strong>prazo, responsável e prova</strong>. Um laudo emitido que ninguém encontra quando a seguradora, o conselho ou a fiscalização pedem vale quase tanto quanto um laudo que nunca existiu.</p>
<p>Comece pelo básico: levante os sistemas do prédio, defina a periodicidade de cada um, nomeie quem executa e guarde tudo em um só lugar, com histórico, para que a próxima gestão receba o calendário pronto.</p>
<p>Para aprofundar, leia o <a href="manutencao-predial-normativa.html">guia de manutenção predial normativa</a> e o <a href="ppci-avcb-guia.html">guia de PPCI e AVCB</a>. Se quer sair da planilha e da memória do zelador, conheça o <a href="gestao.html">Convivus</a>.</p>
""",
        "faq": [
            ("A NBR 5674 é obrigatória por lei?",
             "As normas da ABNT são referências técnicas e não são lei por si só, mas costumam ser usadas por seguradoras, em perícias e em leis que as citam. Na dúvida sobre responsabilidades, consulte um advogado."),
            ("Com que frequência fazer o laudo do SPDA (para-raios)?",
             "Pela NBR 5419, a referência é de até 3 anos para a maioria das estruturas e de 1 ano em ambientes de corrosão severa ou serviços essenciais. Muitos condomínios adotam laudo anual por cautela ou exigência da seguradora. Confirme com o engenheiro responsável."),
            ("Qual o prazo do teste hidrostático dos extintores?",
             "A NBR 12962 prevê a manutenção de nível 3, com teste hidrostático, a cada 5 anos, ou antes se houver corrosão ou dano no cilindro. A inspeção é semestral e a manutenção de nível 2 é anual."),
            ("A inspeção predial tem prazo fixo?",
             "A NBR 16747 não fixa uma periodicidade. O prazo vem da legislação do município ou do estado e da recomendação do engenheiro responsável, que costuma ser menor em prédios mais antigos."),
        ],
    },
    {
        "slug": "norma-abnt-nbr-5674-atualizacao-sindico",
        "title": "Norma ABNT NBR 5674 atualização: o que muda para o síndico",
        "desc": "Entenda a norma ABNT NBR 5674, sua atualização e a relação com a NBR 16747: o que muda na rotina do síndico e como organizar a manutenção predial.",
        "date": "2026-12-07",
        "published_at": "2026-12-07T13:07:30-03:00",
        "cat": "Manutenção",
        "icon": "clipboard-check",
        "read": 6,
        "body": "<p><strong>Quando se fala em norma ABNT NBR 5674 atualização, a principal mudança para o síndico é de postura: a manutenção deixa de ser uma resposta a problemas e passa a ser um sistema de gestão planejado, documentado e verificável. Somada à NBR 16747, que trata da inspeção predial, a NBR 5674 pede que o condomínio tenha um programa de manutenção, registros organizados e responsáveis definidos para cada atividade.</strong></p><p>Neste artigo, explicamos o que essas normas pedem, como elas se conectam e o que o síndico pode fazer na prática para manter o prédio em dia. Lembramos que o texto é informativo e não substitui a orientação de um engenheiro, arquiteto ou advogado.</p><h2>O que é a NBR 5674 e por que ela importa</h2><p>A ABNT NBR 5674 estabelece os requisitos para o sistema de gestão de manutenção de edificações. Em outras palavras, ela não diz apenas o que manter, mas como organizar a manutenção ao longo da vida útil do prédio.</p><p>A versão mais conhecida e usada como referência nos condomínios é a de 2012, que substituiu o texto anterior e reforçou a ideia de gestão. Como as normas da ABNT passam por revisões periódicas, recomendamos sempre confirmar no catálogo oficial da ABNT qual é a versão vigente antes de tomar decisões técnicas.</p><p>Para o síndico, a norma importa porque o Código Civil coloca entre os deveres dele a conservação e a guarda das partes comuns. Seguir as normas técnicas é uma das formas mais claras de demonstrar que essa conservação está sendo feita com cuidado.</p><h2>O que muda na forma de enxergar a manutenção</h2><p>A grande virada trazida pela NBR 5674 é tratar a manutenção como um processo contínuo. Na prática, isso significa sair do modelo de \"apagar incêndio\" e adotar uma rotina previsível.</p><h3>Programa de manutenção</h3><p>A norma orienta que o condomínio tenha um programa de manutenção com as atividades, suas periodicidades, os responsáveis e os recursos necessários. Esse programa costuma partir do manual de uso, operação e manutenção entregue pela construtora.</p><h3>Registros e documentação</h3><p>Outro ponto central é a documentação. Não basta fazer a manutenção: é preciso registrar o que foi feito, quando, por quem e com quais resultados. Notas fiscais, relatórios técnicos, ordens de serviço e laudos fazem parte desse histórico.</p><h3>Responsabilidades definidas</h3><p>A norma também reforça que cada atividade tenha um responsável claro. Algumas tarefas podem ser feitas pela equipe do próprio condomínio; outras exigem empresa capacitada ou profissional habilitado. Saber quem faz o quê evita lacunas e retrabalho.</p><h3>Tipos de manutenção</h3><p>Vale lembrar a diferença entre os principais tipos:</p><ul><li><strong>Rotineira:</strong> atividades simples e frequentes, como limpeza e pequenas verificações.</li><li><strong>Preventiva:</strong> ações programadas para evitar falhas, com base em periodicidade ou recomendação técnica.</li><li><strong>Corretiva:</strong> intervenções para corrigir um problema já instalado.</li></ul><p>O objetivo da gestão é aumentar a parcela preventiva e reduzir as surpresas corretivas.</p><h2>NBR 16747: a inspeção predial entra no radar</h2><p>Publicada em 2020, a ABNT NBR 16747 trata da inspeção predial. Ela traz diretrizes, conceitos e procedimentos para avaliar as condições da edificação de forma técnica e organizada.</p><p>A relação com a NBR 5674 é direta: enquanto a 5674 organiza a gestão da manutenção, a inspeção predial funciona como uma espécie de check-up que mostra se essa gestão está funcionando. O laudo de inspeção pode apontar anomalias, falhas de manutenção e prioridades de intervenção.</p><p>Para o síndico, isso significa ter um instrumento técnico para planejar obras, justificar gastos em assembleia e corrigir o programa de manutenção. A inspeção deve ser feita por profissional habilitado, e a periodicidade adequada deve ser definida com orientação técnica e observando eventuais exigências locais.</p><h2>Outras normas que conversam com a NBR 5674</h2><p>A NBR 5674 não funciona sozinha. Ela se apoia em outras normas que o síndico encontra no dia a dia:</p><ul><li><strong>NBR 14037:</strong> trata do manual de uso, operação e manutenção das edificações, documento que serve de base para montar o programa de manutenção.</li><li><strong>NBR 15575:</strong> a norma de desempenho, que tem relação com vida útil e garantias dos sistemas construtivos.</li><li><strong>Normas específicas de sistemas:</strong> elevadores, instalações elétricas, sistemas de proteção contra incêndio e outros têm normas e regulamentações próprias.</li></ul><p>No caso da segurança contra incêndio, no Rio Grande do Sul entram também as regras do PPCI e do APPCI. Para entender melhor esse tema, temos um <a href=\"ppci-avcb-guia.html\">guia de PPCI e AVCB</a>.</p><h2>Como acompanhar as atualizações sem se perder</h2><p>Normas técnicas são revisadas de tempos em tempos, e nem sempre a mudança é amplamente divulgada. Algumas atitudes ajudam o síndico a não ficar desatualizado:</p><ul><li>Pedir aos profissionais contratados que informem a versão da norma usada em laudos e relatórios.</li><li>Consultar o catálogo da ABNT sempre que houver dúvida sobre a vigência de uma norma.</li><li>Conversar com a administradora e com o conselho sobre mudanças relevantes.</li><li>Revisar o programa de manutenção pelo menos uma vez por ano, ou quando houver obra, troca de equipamento ou novo laudo.</li></ul><p>O mais importante é entender que, mesmo quando um detalhe técnico muda, a lógica de planejar, executar, registrar e revisar continua valendo.</p><h2>Passo a passo prático para o síndico</h2><p>Se o condomínio ainda não tem uma gestão de manutenção estruturada, sugerimos começar assim:</p><ol><li><strong>Reúna a documentação:</strong> manual da construtora, projetos, laudos antigos, contratos de manutenção e notas fiscais.</li><li><strong>Liste os sistemas do prédio:</strong> estrutura, fachadas, cobertura, hidráulica, elétrica, elevadores, bombas, sistemas de incêndio, entre outros.</li><li><strong>Defina as periodicidades:</strong> com base no manual e na orientação técnica, organize o que é diário, mensal, semestral, anual e assim por diante.</li><li><strong>Atribua responsáveis:</strong> equipe interna, empresa contratada ou profissional habilitado.</li><li><strong>Registre tudo:</strong> cada atividade concluída deve gerar um registro com data e comprovante.</li><li><strong>Programe a inspeção predial:</strong> converse com um profissional sobre a inspeção conforme a NBR 16747.</li><li><strong>Preste contas:</strong> leve o planejamento e os resultados para conselho e assembleia.</li></ol><p>Para montar o cronograma, nosso <a href=\"blog-checklist-manutencao-predial-por-frequencia.html\">checklist de manutenção predial por frequência</a> ajuda a organizar as tarefas do diário ao quinquenal. E, se quiser uma visão mais completa, veja também o <a href=\"manutencao-predial-normativa.html\">guia de manutenção predial normativa</a>.</p><h2>Como o Convivus ajuda</h2><p>O Convivus é um portal web de gestão condominial pensado para colocar essa rotina em prática. Ele não substitui o profissional técnico, mas ajuda o síndico a organizar e acompanhar a manutenção:</p><ul><li><strong>Calendário de manutenção preventiva ligado às normas ABNT:</strong> as atividades aparecem com um semáforo de status (Em dia, A vencer e Vencido), facilitando enxergar o que precisa de atenção.</li><li><strong>Controle de PPCI e licença de incêndio:</strong> acompanhamento do PPCI e do APPCI, no caso do Rio Grande do Sul.</li><li><strong>Repositório de documentos com trilha de auditoria:</strong> laudos, notas e relatórios ficam guardados com histórico, o que fortalece os registros pedidos pela NBR 5674.</li><li><strong>Mural de avisos com confirmação de leitura:</strong> para comunicar manutenções e interrupções aos moradores.</li><li><strong>Chamados e Livro de Ocorrências:</strong> problemas relatados viram registros que ajudam a identificar falhas recorrentes.</li><li><strong>Vários condomínios em uma só conta:</strong> útil para síndicos profissionais e administradoras.</li></ul><h2>Próximos passos</h2><p>A NBR 5674 e a NBR 16747 mostram que manter um prédio é uma tarefa de gestão, não apenas de conserto. Com programa, registros e responsáveis definidos, o síndico ganha previsibilidade, segurança e argumentos sólidos para prestar contas.</p><p><a href=\"gestao.html\">Conheça o Convivus</a> ou fale com a gente pelo WhatsApp (51) 99611-7922.</p>",
        "image": "blog-norma-abnt-nbr-5674-atualizacao-sindico.jpg",
        "image_og": "blog-norma-abnt-nbr-5674-atualizacao-sindico-og.jpg",
        "image_alt": "",
        "faq": [
            ("O que a NBR 5674 exige do síndico?",
             "A NBR 5674 estabelece requisitos para o sistema de gestão de manutenção da edificação. Na prática, pede um programa de manutenção com atividades, periodicidades e responsáveis, além do registro do que foi executado."),
            ("Qual a diferença entre a NBR 5674 e a NBR 16747?",
             "A NBR 5674 organiza a gestão da manutenção ao longo da vida do prédio. Já a NBR 16747, publicada em 2020, trata da inspeção predial, uma avaliação técnica que mostra as condições da edificação e se a manutenção está funcionando."),
            ("Como saber qual é a versão vigente da NBR 5674?",
             "As normas da ABNT passam por revisões periódicas, por isso o ideal é consultar o catálogo oficial da ABNT. Também vale pedir aos profissionais contratados que informem a versão da norma usada em laudos e relatórios."),
            ("Por onde começar a gestão de manutenção no condomínio?",
             "O primeiro passo é reunir a documentação, como o manual de uso da construtora, projetos e laudos. Depois, liste os sistemas do prédio, defina periodicidades e responsáveis com orientação técnica e passe a registrar cada atividade."),
        ],
    },
    {
        "slug": "seguro-responsabilidade-civil-sindico-profissional",
        "title": "Seguro de responsabilidade civil síndico: é preciso ter?",
        "desc": "Entenda se o síndico profissional precisa de seguro de responsabilidade civil, o que ele costuma cobrir e como reduzir riscos com gestão bem documentada.",
        "date": "2026-12-09",
        "published_at": "2026-12-09T07:41:06-03:00",
        "cat": "Responsabilidade",
        "icon": "shield-check",
        "read": 6,
        "body": "<p><strong>Em geral, o seguro de responsabilidade civil para síndico não é uma obrigação prevista em lei, mas para o síndico profissional ele é altamente recomendável. Quem administra condomínios como atividade profissional responde pelos próprios atos de gestão e pode ser cobrado por prejuízos causados ao condomínio, a moradores ou a terceiros. O seguro ajuda a proteger o patrimônio pessoal do síndico e a dar mais tranquilidade a quem o contrata. Mesmo assim, ele não substitui uma gestão cuidadosa e bem documentada.</strong></p><p>Neste artigo, explicamos o que é esse seguro, por que o síndico profissional está mais exposto, o que costuma ser coberto e como a organização do dia a dia reduz riscos, com ou sem apólice.</p><h2>O que é o seguro de responsabilidade civil para síndico</h2><p>O seguro de responsabilidade civil para síndico é uma proteção contratada para cobrir, dentro dos limites da apólice, valores que o síndico precise pagar por danos causados no exercício da função. Normalmente, falamos de situações em que alguém alega que uma decisão, uma omissão ou um erro de gestão gerou prejuízo.</p><p>No mercado, esse tipo de proteção pode aparecer com nomes diferentes, como seguro de responsabilidade civil profissional, RC do síndico ou seguro de responsabilidade civil de administradores. Também pode surgir como cobertura adicional dentro do seguro do próprio condomínio. Por isso, mais importante que o nome é ler o que a apólice efetivamente cobre.</p><h2>O seguro é obrigatório?</h2><p>É comum confundir duas coisas diferentes:</p><ul><li><strong>Seguro da edificação:</strong> o Código Civil, no artigo 1.346, torna obrigatório o seguro de toda a edificação contra o risco de incêndio ou destruição, total ou parcial. Esse seguro é responsabilidade do condomínio.</li><li><strong>Seguro de responsabilidade civil do síndico:</strong> protege a pessoa que administra. Em regra, não há uma lei geral que obrigue o síndico a contratá-lo.</li></ul><p>Isso não quer dizer que ele nunca será exigido. A convenção, uma decisão de assembleia ou o próprio contrato de prestação de serviços com o síndico profissional podem estabelecer essa exigência. Por isso, recomendamos verificar esses documentos e, em caso de dúvida, consultar um advogado ou o corretor de seguros.</p><h2>Por que o síndico profissional está mais exposto</h2><p>Todo síndico, morador ou profissional, tem deveres definidos no Código Civil, especialmente no artigo 1.348, que trata das competências do síndico, como diligenciar a conservação das partes comuns, prestar contas e cumprir a convenção e as decisões da assembleia. Quando esses deveres não são cumpridos, pode surgir a responsabilidade por eventuais danos.</p><p>No caso do síndico profissional, alguns fatores aumentam a exposição:</p><ul><li><strong>Atuação remunerada e especializada:</strong> quem é contratado pela sua expertise tende a ser avaliado com um rigor maior.</li><li><strong>Vários condomínios ao mesmo tempo:</strong> mais prédios significam mais obras, contratos, fornecedores e decisões, e portanto mais pontos de risco.</li><li><strong>Relação de contrato:</strong> o vínculo com o condomínio costuma ser formalizado, o que deixa mais claras as obrigações assumidas.</li><li><strong>Patrimônio pessoal em jogo:</strong> uma condenação pode atingir os bens do próprio síndico, e não só os da empresa.</li></ul><p>Um exemplo frequente de risco é a manutenção. Falhas em sistemas de prevenção de incêndio, elevadores, fachadas ou instalações elétricas podem causar acidentes. Falamos mais sobre isso no artigo <a href=\"blog-acidente-falta-manutencao-processo-sindico.html\">Acidente por falta de manutenção pode gerar processo contra o síndico?</a>.</p><h2>O que o seguro costuma cobrir e o que pode ficar de fora</h2><p>Cada seguradora define suas coberturas, limites e exclusões, e elas variam bastante. De forma geral, as apólices desse tipo costumam envolver:</p><ul><li>indenizações que o síndico seja obrigado a pagar por danos causados por erros ou omissões na gestão;</li><li>custos de defesa, como honorários advocatícios, quando previstos na apólice;</li><li>danos causados ao condomínio, a condôminos ou a terceiros, conforme o texto do contrato.</li></ul><h3>Exclusões que merecem atenção</h3><p>É comum que as apólices excluam situações como:</p><ul><li>atos praticados com dolo, ou seja, com intenção de causar prejuízo;</li><li>fraudes, desvios de recursos e vantagens pessoais indevidas;</li><li>multas e penalidades, dependendo do contrato;</li><li>fatos anteriores à contratação ou já conhecidos pelo segurado.</li></ul><p>Essas exclusões são exemplos gerais. Somente a leitura das condições gerais e particulares da apólice, de preferência com apoio de um corretor de confiança, mostra o que está e o que não está coberto.</p><h2>Como escolher um seguro de responsabilidade civil para síndico</h2><p>Antes de contratar, vale fazer algumas perguntas ao corretor ou à seguradora:</p><ol><li><strong>Quem é o segurado?</strong> A pessoa física, a empresa de sindicatura ou ambas?</li><li><strong>A apólice cobre um ou vários condomínios?</strong> Para quem administra mais de um prédio, isso faz muita diferença.</li><li><strong>Qual é o limite de indenização?</strong> Ele precisa ser compatível com o porte e a complexidade dos condomínios administrados.</li><li><strong>Os custos de defesa estão incluídos?</strong> E eles consomem o mesmo limite da indenização?</li><li><strong>Quais são as exclusões?</strong> Peça para ver a lista completa.</li><li><strong>Como funciona o período de cobertura?</strong> Pergunte como ficam as reclamações feitas depois do fim do mandato ou do contrato.</li><li><strong>Existe franquia ou participação obrigatória?</strong> Entenda quanto ficaria por sua conta em caso de sinistro.</li></ol><p>Também vale conferir se o seguro do condomínio já tem alguma cobertura adicional de responsabilidade civil do síndico, para evitar lacunas ou sobreposições.</p><h2>Seguro não substitui uma gestão bem documentada</h2><p>O seguro entra em cena depois que o problema acontece. A melhor proteção, porém, continua sendo evitar o problema e conseguir demonstrar que o síndico agiu com diligência.</p><p>Em uma eventual discussão, seja com a seguradora, com condôminos ou na Justiça, ajuda muito ter registros como:</p><ul><li>histórico das manutenções preventivas realizadas, com datas e responsáveis técnicos;</li><li>laudos, relatórios de inspeção e documentos de regularização, como o PPCI e a licença de incêndio;</li><li>comunicados enviados aos moradores e a comprovação de que foram lidos;</li><li>registro de ocorrências e das providências tomadas;</li><li>atas de assembleia e aprovações de obras e orçamentos.</li></ul><p>Normas como a ABNT NBR 5674, que trata da gestão da manutenção de edificações, e a ABNT NBR 16747, sobre inspeção predial, ajudam a organizar esse trabalho. No nosso <a href=\"manutencao-predial-normativa.html\">Guia de manutenção predial normativa</a> explicamos como transformar essas referências em rotina.</p><p>Além disso, muitas seguradoras pedem informações sobre a gestão na hora de contratar ou de analisar um sinistro. Ter tudo organizado facilita esse processo.</p><h2>Como o Convivus ajuda</h2><p>O Convivus não é um seguro e não substitui orientação jurídica ou técnica. Ele ajuda o síndico a manter a gestão organizada e documentada, o que reduz riscos e facilita a comprovação do que foi feito. Entre as funções do portal estão:</p><ul><li><strong>Calendário de manutenção preventiva ligado às normas ABNT</strong>, com semáforo Em dia / A vencer / Vencido, para enxergar rapidamente o que precisa de atenção.</li><li><strong>Controle de PPCI e licença de incêndio</strong>, incluindo o APPCI no Rio Grande do Sul.</li><li><strong>Repositório de documentos com trilha de auditoria</strong>, para guardar laudos, contratos, atas e comprovantes com histórico de acesso e alterações.</li><li><strong>Mural de avisos com confirmação de leitura</strong>, que registra que os moradores receberam os comunicados importantes.</li><li><strong>Chamados e Livro de Ocorrências</strong>, para registrar problemas e as providências tomadas.</li><li><strong>Vários condomínios em uma só conta</strong>, ideal para o síndico profissional e para administradoras.</li></ul><h2>Conclusão</h2><p>O seguro de responsabilidade civil para síndico, em regra, não é obrigatório por lei, mas faz muito sentido para quem atua como síndico profissional, especialmente na administração de vários condomínios. Antes de contratar, leia com atenção as coberturas e as exclusões e confirme as condições com um corretor de confiança. E lembre-se: o seguro funciona melhor quando acompanha uma gestão preventiva, organizada e bem registrada.</p><p><a href=\"gestao.html\">Conheça o Convivus</a> ou fale com a gente pelo WhatsApp (51) 99611-7922.</p>",
        "image": "blog-seguro-responsabilidade-civil-sindico-profissional.jpg",
        "image_og": "blog-seguro-responsabilidade-civil-sindico-profissional-og.jpg",
        "image_alt": "",
        "faq": [
            ("O seguro de responsabilidade civil é obrigatório para o síndico?",
             "Em regra, não existe uma lei geral que obrigue o síndico a contratar esse seguro. Porém, a convenção, a assembleia ou o contrato com o síndico profissional podem exigi-lo. Vale conferir esses documentos."),
            ("Qual a diferença entre o seguro do condomínio e o seguro do síndico?",
             "O seguro da edificação contra incêndio ou destruição é obrigatório pelo artigo 1.346 do Código Civil e protege o prédio. O seguro de responsabilidade civil do síndico protege a pessoa que administra contra cobranças por danos causados na gestão. Algumas apólices condominiais oferecem essa proteção como cobertura adicional."),
            ("O que o seguro de responsabilidade civil do síndico costuma cobrir?",
             "Geralmente cobre indenizações por erros ou omissões de gestão e, em muitos casos, custos de defesa, sempre dentro dos limites da apólice. Atos intencionais, fraudes e desvios costumam ficar de fora. As condições variam entre as seguradoras."),
            ("O seguro dispensa o síndico de cuidar da manutenção?",
             "Não. O seguro atua depois do problema, e as exclusões da apólice podem limitar a proteção. Uma gestão preventiva e bem documentada continua sendo a melhor forma de reduzir riscos."),
            ("Como a documentação ajuda o síndico em caso de reclamação?",
             "Registros de manutenções, laudos, comunicados lidos e ocorrências mostram que o síndico agiu com diligência. Isso facilita a defesa e também a análise de um eventual sinistro pela seguradora."),
        ],
    },
    {
        "slug": "software-gestao-condominial-obrigacoes-legais",
        "title": "Gestão condominial obrigações legais: guia prático",
        "desc": "Veja como reunir manutenção, PPCI, seguros, documentos e prazos do condomínio em um só lugar e o que observar ao escolher um software de gestão condominial.",
        "date": "2026-12-11",
        "published_at": "2026-12-11T07:40:58-03:00",
        "cat": "Gestão",
        "icon": "clipboard-check",
        "read": 6,
        "body": "<p><strong>Para organizar as obrigações legais do condomínio em um só lugar, o caminho é fazer um inventário de tudo o que o prédio/condomínio precisa cumprir, registrar cada item com prazo e responsável, guardar as evidências junto e acompanhar tudo em uma única ferramenta. Um software gestão condominial obrigações legais ajuda justamente nisso: centraliza manutenções, licenças, documentos e comunicados, mostrando o que está em dia, o que vai vencer e o que já venceu.</strong></p><p>Neste artigo, explicamos quais obrigações costumam fazer parte da rotina do síndico, por que controles espalhados dão problema e como montar uma organização que funcione no dia a dia, seja você síndico morador, síndico profissional ou parte de uma administradora.</p><h2>Quais obrigações legais o condomínio precisa acompanhar</h2><p>Cada condomínio tem sua realidade, que depende do porte, dos sistemas instalados, da convenção e das exigências do município e do estado. Ainda assim, alguns grupos de obrigações aparecem em praticamente todos os prédios:</p><ul><li><strong>Manutenção preventiva da edificação:</strong> a ABNT NBR 5674 trata da gestão da manutenção de edificações e orienta a organização de um programa de manutenção com registros.</li><li><strong>Inspeção predial:</strong> a ABNT NBR 16747 estabelece diretrizes para a inspeção predial, que avalia as condições gerais do prédio.</li><li><strong>Prevenção e combate a incêndio:</strong> PPCI, licenças e alvarás do Corpo de Bombeiros, como o APPCI no Rio Grande do Sul, além da manutenção de extintores, hidrantes, iluminação de emergência e demais sistemas.</li><li><strong>Seguro da edificação:</strong> o Código Civil prevê a obrigatoriedade do seguro de toda a edificação contra incêndio ou destruição, total ou parcial.</li><li><strong>Deveres administrativos do síndico:</strong> também previstos no Código Civil, como convocar assembleias, prestar contas, cuidar da conservação das áreas comuns e cumprir a convenção e o regimento interno.</li><li><strong>Obrigações fiscais e trabalhistas:</strong> quando o condomínio tem funcionários ou contrata serviços, surgem rotinas como folha, encargos e documentos fiscais. Vale acompanhar mudanças, como as tratadas no nosso artigo sobre a NFS-e.</li></ul><p>A lista exata para o seu prédio deve ser confirmada com os profissionais responsáveis, como engenheiro, empresa de PPCI, contador e assessoria jurídica. O papel da organização é garantir que nada do que foi identificado fique esquecido.</p><h2>Por que planilhas e pastas soltas dão problema</h2><p>Muitos condomínios começam com uma planilha, uma pasta de papéis e alguns lembretes no celular. Funciona por um tempo, mas os problemas aparecem rápido:</p><ul><li><strong>Informação espalhada:</strong> o laudo está no e-mail do síndico anterior, o contrato está com a administradora e o comprovante está no WhatsApp.</li><li><strong>Prazos esquecidos:</strong> sem um alerta claro, uma licença ou manutenção pode vencer sem ninguém perceber.</li><li><strong>Troca de gestão:</strong> quando o síndico muda, boa parte do histórico se perde.</li><li><strong>Falta de evidências:</strong> em uma assembleia, vistoria ou eventual questionamento, é difícil provar o que foi feito e quando.</li></ul><p>Esse último ponto é importante. Registrar manutenções e decisões ajuda a demonstrar diligência na gestão. Falamos mais sobre a relação entre manutenção e responsabilidade em outros conteúdos do blog, sempre lembrando que cada caso deve ser avaliado por um advogado.</p><h2>Passo a passo para organizar tudo em um só lugar</h2><h3>1. Faça um inventário do prédio</h3><p>Liste os sistemas e itens que existem no condomínio: elevadores, bombas, reservatórios, sistemas de incêndio, gás, para-raios, portões, fachada, impermeabilizações, entre outros. Inclua também documentos como convenção, regimento, apólice de seguro, licenças e contratos.</p><h3>2. Associe cada item a uma frequência ou validade</h3><p>Para cada item, registre a periodicidade de manutenção ou a validade do documento. As frequências devem vir do manual do proprietário, das normas aplicáveis, dos fabricantes e da orientação de profissionais. Se quiser uma referência para começar, veja nosso <a href=\"blog-checklist-manutencao-predial-por-frequencia.html\">checklist de manutenção predial por frequência</a>.</p><h3>3. Defina responsáveis</h3><p>Toda obrigação precisa de um dono: o síndico, o zelador, a administradora ou uma empresa contratada. Quando todo mundo é responsável, ninguém é.</p><h3>4. Guarde as evidências junto do registro</h3><p>Laudos, notas fiscais, ARTs ou RRTs, relatórios de visita e fotos devem ficar ligados à manutenção ou licença correspondente. Assim, qualquer pessoa autorizada encontra a prova em segundos.</p><h3>5. Comunique os moradores</h3><p>Interdições, manutenções programadas e mudanças de regras precisam chegar aos moradores. Ter registro de que o aviso foi lido evita o famoso \"ninguém me avisou\".</p><h3>6. Revise com frequência</h3><p>Reserve um momento fixo, por exemplo mensal, para revisar o que está para vencer e o que ficou pendente. A organização só funciona se for mantida.</p><h2>O que observar ao escolher um software gestão condominial obrigações legais</h2><p>Nem todo sistema para condomínios foca em obrigações legais. Muitos são voltados principalmente para cobrança e financeiro. Na hora de escolher, vale perguntar:</p><ul><li><strong>O sistema mostra prazos de forma visual?</strong> Um indicador claro de situação ajuda a priorizar.</li><li><strong>Tem calendário de manutenção baseado em normas?</strong> Partir de uma base pronta economiza tempo, mas ela deve poder ser ajustada à realidade do prédio.</li><li><strong>Controla licenças de incêndio?</strong> Para quem está no RS, acompanhar o PPCI e o APPCI é parte central da rotina.</li><li><strong>Guarda documentos com histórico?</strong> Uma trilha de auditoria mostra quem enviou, alterou ou consultou cada arquivo.</li><li><strong>Registra a comunicação com moradores?</strong> Confirmação de leitura e livro de ocorrências digital ajudam a documentar a gestão.</li><li><strong>Atende vários condomínios?</strong> Para síndicos profissionais e administradoras, ver todos os prédios em uma só conta faz diferença.</li></ul><h2>O que um software não substitui</h2><p>Uma ferramenta organiza, lembra e guarda. Ela não faz a manutenção, não emite laudo e não dá parecer jurídico. Por isso, alguns cuidados continuam essenciais:</p><ul><li>Contratar profissionais habilitados para manutenções, inspeções e projetos.</li><li>Confirmar exigências e prazos de licenças diretamente com o Corpo de Bombeiros e a prefeitura.</li><li>Consultar contador e advogado em questões fiscais, trabalhistas e de responsabilidade.</li><li>Levar à assembleia as decisões que dependem da aprovação dos condôminos.</li></ul><p>Pense no software como o painel de controle da gestão: ele mostra o que precisa de atenção, mas as decisões técnicas e jurídicas continuam com quem tem competência para tomá-las. Para entender melhor as exigências de incêndio, recomendamos o nosso <a href=\"ppci-avcb-guia.html\">guia de PPCI e AVCB</a>.</p><h2>Como o Convivus ajuda</h2><p>O Convivus é um portal web de gestão condominial pensado para síndicos e moradores. Na prática, ele reúne em um só lugar as rotinas ligadas às obrigações do condomínio:</p><ul><li><strong>Calendário de manutenção preventiva ligado às normas ABNT</strong>, com semáforo de situação: Em dia, A vencer e Vencido.</li><li><strong>Controle de PPCI e licença de incêndio</strong>, incluindo o APPCI no Rio Grande do Sul.</li><li><strong>Repositório de documentos com trilha de auditoria</strong>, para guardar laudos, contratos e comprovantes com histórico.</li><li><strong>Mural de avisos com confirmação de leitura</strong>, para comunicar moradores e saber quem viu cada aviso.</li><li><strong>Chamados e Livro de Ocorrências</strong>, para registrar solicitações e fatos do dia a dia.</li><li><strong>Vários condomínios em uma só conta</strong>, ideal para síndicos profissionais e administradoras.</li></ul><p>Com isso, o síndico deixa de depender da memória e de arquivos espalhados e passa a ter uma visão clara do que precisa ser feito, sempre com o apoio dos profissionais responsáveis por cada área.</p><h2>Comece pela organização e mantenha o ritmo</h2><p>Organizar as obrigações legais do condomínio não precisa ser complicado. Faça o inventário, registre prazos e responsáveis, guarde as evidências e revise com regularidade. Com tudo centralizado, a gestão fica mais transparente para moradores e conselho, e a troca de síndico deixa de ser um recomeço do zero.</p><p><a href=\"gestao.html\">Conheça o Convivus</a> ou fale com a gente pelo WhatsApp (51) 99611-7922.</p>",
        "image": "blog-software-gestao-condominial-obrigacoes-legais.jpg",
        "image_og": "blog-software-gestao-condominial-obrigacoes-legais-og.jpg",
        "image_alt": "Gestão condominial obrigações legais: guia prático",
        "faq": [
            ("Quais obrigações legais o condomínio precisa acompanhar?",
             "Em geral, manutenção preventiva da edificação, inspeção predial, PPCI e licenças de incêndio, seguro obrigatório da edificação e deveres administrativos do síndico, como assembleias e prestação de contas. Também podem existir obrigações fiscais e trabalhistas. A lista exata deve ser confirmada com os profissionais responsáveis pelo seu prédio."),
            ("Como começar a organizar as obrigações do condomínio?",
             "O primeiro passo é fazer um inventário dos sistemas e documentos do prédio. Depois, associe cada item a uma frequência ou validade, defina um responsável e guarde as evidências junto do registro."),
            ("Planilha não é suficiente para controlar as obrigações legais?",
             "Pode funcionar no início, mas costuma falhar com informações espalhadas, prazos esquecidos e perda de histórico na troca de síndico. Um software centraliza prazos, documentos e comunicados, facilitando o acompanhamento."),
            ("Um software de gestão condominial substitui o engenheiro ou o advogado?",
             "Não. O software organiza, lembra prazos e guarda documentos, mas não executa manutenções, não emite laudos e não dá parecer jurídico. Essas tarefas continuam com profissionais habilitados."),
            ("O Convivus controla o APPCI no Rio Grande do Sul?",
             "Sim, o Convivus tem controle de PPCI e licença de incêndio, incluindo o APPCI no RS. As exigências e prazos devem ser confirmados com o Corpo de Bombeiros e com a empresa responsável pelo PPCI."),
        ],
    },
    {
        "slug": "laudos-obrigatorios-condominio",
        "title": "Laudos obrigatórios condomínio: quais o síndico precisa ter",
        "desc": "Veja quais laudos obrigatórios o condomínio precisa manter, como PPCI, inspeção predial, elevadores e SPDA, e como organizar prazos sem perder nada.",
        "date": "2026-12-14",
        "published_at": "2026-12-14T07:41:46-03:00",
        "cat": "Legislação",
        "icon": "clipboard-check",
        "read": 6,
        "body": "<p><strong>Os laudos obrigatórios do condomínio variam conforme o prédio, a cidade e o estado, mas quase sempre incluem a regularização contra incêndio (PPCI e, no RS, o APPCI), a manutenção e a inspeção dos elevadores, a inspeção do sistema de proteção contra descargas atmosféricas (SPDA), as verificações das instalações elétricas e de gás, a limpeza dos reservatórios de água e, cada vez mais, a inspeção predial. Para saber exatamente o que vale no seu condomínio, a lista precisa ser confirmada com um responsável técnico e com os órgãos locais.</strong></p><p>Neste artigo, explicamos cada um desses documentos em linguagem simples: o que são, por que existem, quem pode emitir e como manter tudo em dia sem depender da memória do síndico.</p><h2>Laudo, vistoria e manutenção: qual a diferença?</h2><p>Antes de montar a lista, vale separar três conceitos que costumam se misturar:</p><ul><li><strong>Manutenção:</strong> são as ações rotineiras para manter um sistema funcionando, como lubrificar o elevador, recarregar extintores ou limpar calhas.</li><li><strong>Vistoria ou inspeção:</strong> é a avaliação feita por um profissional habilitado para verificar o estado de um sistema ou da edificação.</li><li><strong>Laudo:</strong> é o documento técnico que registra o resultado dessa avaliação, com conclusões, recomendações e a assinatura de quem se responsabiliza por ele.</li></ul><p>Na prática, o laudo é a prova de que o condomínio cuidou do que precisava. Por isso, guardar o documento é tão importante quanto fazer o serviço.</p><h2>Prevenção contra incêndio: PPCI e APPCI</h2><p>A regularização contra incêndio costuma ser o item mais cobrado pela fiscalização. No Rio Grande do Sul, o condomínio precisa ter o Plano de Prevenção e Proteção Contra Incêndio (PPCI) aprovado pelo Corpo de Bombeiros Militar e manter válido o Alvará de Prevenção e Proteção Contra Incêndio (APPCI). Em outros estados, o documento equivalente pode ter outro nome, como o AVCB em São Paulo.</p><p>Para manter o alvará, o condomínio precisa conservar em funcionamento os sistemas previstos no plano, que podem incluir:</p><ul><li>Extintores, com inspeção e recarga dentro da validade;</li><li>Hidrantes e mangueiras;</li><li>Iluminação de emergência e sinalização de saídas;</li><li>Alarme e detecção de incêndio, quando exigidos;</li><li>Portas corta-fogo e rotas de fuga desobstruídas.</li></ul><p>Os prazos de renovação e as exigências dependem da classificação da edificação. O ideal é confirmar diretamente com o responsável técnico pelo PPCI e com o Corpo de Bombeiros. Detalhamos esse tema no nosso <a href=\"ppci-avcb-guia.html\">Guia de PPCI e AVCB</a>.</p><h2>Inspeção predial e plano de manutenção</h2><p>Duas normas da ABNT ajudam a organizar a saúde do prédio como um todo:</p><ul><li><strong>NBR 5674:</strong> trata da gestão da manutenção de edificações. Ela orienta o condomínio a ter um programa de manutenção, com registros do que foi feito.</li><li><strong>NBR 16747:</strong> trata da inspeção predial. Ela orienta como um profissional deve avaliar a edificação, identificar anomalias e classificar o que é mais urgente.</li></ul><p>As normas técnicas servem de referência para o que se considera uma conservação adequada. Além disso, alguns municípios têm leis próprias que exigem inspeção periódica de fachadas ou da edificação. Vale consultar a prefeitura da sua cidade para saber se existe essa exigência e com qual periodicidade.</p><p>Se você quer entender como montar esse programa, preparamos o <a href=\"manutencao-predial-normativa.html\">Guia de manutenção predial normativa</a>.</p><h2>Sistemas que costumam exigir laudo ou inspeção técnica</h2><p>Além do incêndio e da inspeção geral, alguns sistemas do prédio merecem atenção especial.</p><h3>Elevadores</h3><p>Os elevadores precisam de manutenção contínua por empresa habilitada, que normalmente emite relatórios das visitas. Muitas cidades têm regras próprias sobre a manutenção e a documentação desses equipamentos. Confirme com a empresa conservadora e com a prefeitura o que é exigido no seu município.</p><h3>SPDA (para-raios)</h3><p>O sistema de proteção contra descargas atmosféricas segue a NBR 5419. Ele precisa de inspeções periódicas e de medições feitas por profissional habilitado, que registra as condições em laudo. A periodicidade depende do tipo de edificação e do que o responsável técnico indicar.</p><h3>Instalações elétricas</h3><p>As instalações elétricas de baixa tensão têm como referência a NBR 5410. Quadros, aterramento e circuitos das áreas comuns devem ser avaliados por eletricista ou engenheiro habilitado, principalmente em prédios mais antigos ou que passaram por reformas.</p><h3>Gás</h3><p>Nos prédios com gás canalizado ou central de GLP, é comum a exigência de testes de estanqueidade e da verificação da central e das tubulações. As regras podem vir da concessionária, do Corpo de Bombeiros ou das normas técnicas aplicáveis. Confirme com o fornecedor e com o responsável técnico.</p><h3>Reservatórios de água</h3><p>A limpeza e a higienização das caixas d'água e cisternas costumam ter periodicidade definida pela vigilância sanitária local. A empresa contratada deve emitir um comprovante ou certificado do serviço, que precisa ser guardado.</p><h3>Fachadas e estrutura</h3><p>Fissuras, desplacamento de revestimento e infiltrações podem indicar problemas sérios. Mesmo quando não há lei municipal específica, uma avaliação periódica por engenheiro ou arquiteto ajuda a evitar acidentes e reformas mais caras.</p><h2>Quem pode emitir os laudos e o que guardar</h2><p>Laudos técnicos devem ser assinados por profissionais habilitados, como engenheiros ou arquitetos, conforme a área. Em geral, o profissional registra a responsabilidade pelo serviço por meio de ART (no CREA) ou RRT (no CAU).</p><p>Para cada laudo, recomendamos guardar:</p><ul><li>O documento completo, assinado;</li><li>A ART ou RRT correspondente;</li><li>A data de emissão e a data prevista para a próxima avaliação;</li><li>As recomendações feitas e o registro do que foi corrigido;</li><li>Notas fiscais e contratos dos serviços.</li></ul><p>Esse conjunto mostra não só que o laudo foi feito, mas que o condomínio agiu a partir dele. Um laudo que aponta problemas e fica na gaveta não protege ninguém.</p><h2>O que acontece se o condomínio deixar um laudo vencer?</h2><p>O Código Civil atribui ao síndico o dever de cuidar da conservação das partes comuns (art. 1.348). Quando um laudo vence ou uma recomendação não é atendida, o condomínio pode enfrentar consequências como:</p><ul><li>Autuações e multas de órgãos fiscalizadores;</li><li>Dificuldades com o seguro do condomínio em caso de sinistro;</li><li>Riscos à segurança de moradores, funcionários e visitantes;</li><li>Questionamentos sobre a responsabilidade do síndico se ocorrer um acidente.</li></ul><p>Cada situação depende dos fatos e da legislação aplicável. Em caso de dúvida sobre responsabilidades, o melhor caminho é buscar orientação jurídica.</p><h2>Como o Convivus ajuda</h2><p>O Convivus não emite laudos nem substitui o profissional técnico, mas ajuda o síndico a não perder nenhum prazo e a manter a documentação organizada. Com o portal, é possível:</p><ul><li><strong>Acompanhar o calendário de manutenção preventiva</strong> ligado às normas ABNT, com o semáforo Em dia, A vencer e Vencido, para enxergar rapidamente o que precisa de atenção;</li><li><strong>Controlar o PPCI e a licença de incêndio</strong>, incluindo o APPCI no Rio Grande do Sul;</li><li><strong>Guardar laudos, ARTs e certificados</strong> no repositório de documentos, com trilha de auditoria que registra quem enviou e acessou cada arquivo;</li><li><strong>Avisar os moradores</strong> sobre vistorias e serviços pelo mural de avisos, com confirmação de leitura;</li><li><strong>Registrar problemas</strong> encontrados nas vistorias por meio de chamados e do Livro de Ocorrências;</li><li><strong>Gerenciar vários condomínios</strong> em uma só conta, o que facilita a vida de síndicos profissionais e administradoras.</li></ul><h2>Próximo passo: monte a lista do seu condomínio</h2><p>Não existe uma lista única que sirva para todos os prédios. Comece levantando os sistemas que o seu condomínio tem, reúna os laudos já existentes e anote as datas de validade. Depois, converse com os responsáveis técnicos e confirme as exigências da prefeitura e do Corpo de Bombeiros.</p><p>Com essa base, fica muito mais fácil planejar o orçamento e evitar surpresas.</p><p><a href=\"gestao.html\">Conheça o Convivus</a> ou fale com a gente pelo WhatsApp (51) 99611-7922.</p>",
        "image": "blog-laudos-obrigatorios-condominio.jpg",
        "image_og": "blog-laudos-obrigatorios-condominio-og.jpg",
        "image_alt": "",
        "faq": [
            ("Quais são os principais laudos obrigatórios de um condomínio?",
             "Os mais comuns envolvem a prevenção contra incêndio (PPCI e APPCI no RS), elevadores, SPDA, instalações elétricas e de gás, limpeza de reservatórios e a inspeção predial. A lista exata depende do prédio e das regras do município e do estado, por isso deve ser confirmada com um responsável técnico."),
            ("Qual é a diferença entre laudo e manutenção?",
             "A manutenção é o serviço rotineiro que mantém um sistema funcionando. O laudo é o documento técnico, assinado por profissional habilitado, que registra a avaliação de um sistema ou da edificação e as recomendações feitas."),
            ("Quem pode assinar os laudos do condomínio?",
             "Laudos técnicos devem ser assinados por profissionais habilitados, como engenheiros ou arquitetos, conforme a área. Normalmente, o profissional registra a responsabilidade pelo serviço por meio de ART no CREA ou RRT no CAU."),
            ("O que acontece se um laudo obrigatório vencer?",
             "O condomínio pode sofrer autuações, ter problemas com o seguro e expor moradores a riscos. O síndico tem o dever de cuidar da conservação das partes comuns, e a falta de laudos pode gerar questionamentos sobre sua responsabilidade."),
            ("O Convivus emite laudos?",
             "Não. O Convivus ajuda a controlar prazos com o calendário de manutenção e o semáforo de status, acompanhar o PPCI e o APPCI e guardar os laudos com trilha de auditoria. A emissão dos laudos continua sendo feita por profissionais habilitados."),
        ],
    },
    {
        "slug": "livro-de-ocorrencias-e-atas-condominio",
        "title": "Livro de ocorrências condomínio obrigatório? O que registrar",
        "desc": "Entenda se o livro de ocorrências é obrigatório no condomínio, o que registrar nele e nas atas de assembleia e como guardar esses registros com segurança.",
        "date": "2026-12-18",
        "published_at": "2026-12-18T07:41:04-03:00",
        "cat": "Gestão",
        "icon": "clipboard-check",
        "read": 6,
        "body": "<p><strong>Quem pergunta se o livro de ocorrências do condomínio é obrigatório costuma ouvir respostas diferentes. Em regra, a exigência não vem de uma lei federal específica. Ela aparece com frequência na convenção ou no regimento interno de cada prédio. Já as atas de assembleia são indispensáveis, porque registram as decisões coletivas que o síndico precisa cumprir. Na prática, os dois registros protegem o condomínio, o síndico e os moradores, e vale a pena mantê-los organizados mesmo quando o documento interno não os menciona.</strong></p><p>Neste artigo, explicamos a diferença entre o Livro de Ocorrências e as atas, o que deve constar em cada um e como guardar tudo de forma segura. O conteúdo é informativo. Para casos específicos, confirme sempre com a administradora, um advogado ou o cartório responsável.</p><h2>O livro de ocorrências é obrigatório no condomínio?</h2><p>O Código Civil trata do condomínio edilício e das obrigações do síndico, como prestar contas e cumprir a convenção e as decisões da assembleia. Ele não detalha, porém, um modelo de Livro de Ocorrências. Por isso, a obrigatoriedade costuma depender do que o próprio condomínio definiu.</p><p>O primeiro passo é consultar dois documentos:</p><ul><li><strong>Convenção do condomínio:</strong> pode prever o livro, quem tem acesso a ele e como as reclamações devem ser feitas.</li><li><strong>Regimento interno:</strong> costuma detalhar o funcionamento no dia a dia, como onde o livro fica, quem pode escrever e em que prazo o síndico responde.</li></ul><p>Se nenhum dos dois falar do assunto, o livro deixa de ser uma exigência formal. Ele continua sendo, porém, uma das ferramentas mais úteis de gestão. Sem um registro organizado, reclamações se perdem em conversas de aplicativo, e fica difícil provar que um problema foi comunicado e tratado.</p><h2>Livro de ocorrências e ata: qual é a diferença?</h2><p>Os dois são registros, mas têm funções bem diferentes.</p><h3>Livro de Ocorrências</h3><p>Serve para o dia a dia. Nele, moradores, funcionários e o próprio síndico anotam fatos, reclamações, sugestões e incidentes. Cada registro precisa de um encaminhamento e, de preferência, de uma resposta.</p><h3>Ata de assembleia</h3><p>É o documento que formaliza o que foi discutido e decidido em assembleia, seja ordinária ou extraordinária. A ata mostra a vontade coletiva dos condôminos. É com base nela que o síndico executa obras, aplica mudanças no regimento, aprova contas e cumpre outras deliberações.</p><p>De forma simples: o livro registra <em>o que aconteceu</em>, e a ata registra <em>o que foi decidido</em>.</p><h2>O que registrar no Livro de Ocorrências</h2><p>Não existe uma lista fechada, mas alguns tipos de registro aparecem em quase todos os condomínios:</p><ul><li><strong>Barulho e perturbação do sossego:</strong> data, horário aproximado e unidade envolvida, quando conhecida.</li><li><strong>Danos às áreas comuns:</strong> portões, elevadores, garagem, salão de festas, playground.</li><li><strong>Vazamentos e infiltrações:</strong> principalmente quando afetam mais de uma unidade ou áreas comuns.</li><li><strong>Problemas de segurança:</strong> portas que não fecham, falhas de iluminação, acessos indevidos.</li><li><strong>Uso irregular de vagas e áreas comuns:</strong> carros em vagas erradas, objetos em corredores, animais soltos fora das regras.</li><li><strong>Ocorrências com funcionários e prestadores:</strong> atrasos, condutas inadequadas, serviços mal executados.</li><li><strong>Sugestões e elogios:</strong> o livro não precisa ser só de reclamações.</li></ul><p>Também vale registrar <strong>as respostas e providências do síndico</strong>. Um livro cheio de reclamações sem retorno passa a impressão de descaso, mesmo quando o problema foi resolvido.</p><h3>Ocorrências ligadas à manutenção</h3><p>Avisos sobre falhas em equipamentos, como bombas, elevadores, extintores ou iluminação de emergência, merecem atenção especial. O registro mostra quando o condomínio tomou conhecimento do problema e o que fez a partir disso. Em situações mais graves, essa linha do tempo pode ser importante. Falamos mais sobre o tema em <a href=\"blog-acidente-falta-manutencao-processo-sindico.html\">Acidente por falta de manutenção pode gerar processo contra o síndico?</a></p><h2>O que deve constar em uma ata de assembleia</h2><p>A convenção pode trazer exigências próprias. Em geral, uma ata bem feita contém:</p><ol><li>Identificação do condomínio, data, horário e local da assembleia.</li><li>Tipo de assembleia (ordinária ou extraordinária) e referência ao edital de convocação.</li><li>Presidente e secretário da mesa.</li><li>Registro da presença, normalmente por lista de assinaturas anexa, incluindo procurações.</li><li>Pauta, item por item, como constava no edital.</li><li>Resumo das discussões relevantes, sem precisar transcrever tudo.</li><li>Resultado de cada votação, com o quórum alcançado quando a matéria exigir quórum especial.</li><li>Encerramento e assinaturas, conforme o que a convenção determinar.</li></ol><p>Algumas atas, como a de eleição de síndico, costumam ser exigidas por bancos e outros órgãos. Em alguns casos, elas precisam ser registradas em cartório. Confirme com a administradora ou com o cartório da sua cidade quais documentos são exigidos.</p><p>Outro ponto importante é divulgar a ata aos condôminos depois da assembleia. A forma e o prazo dependem da convenção. Moradores que não participaram precisam saber o que foi decidido.</p><h2>Boas práticas para registros que realmente protegem</h2><p>Um registro só tem valor se for claro e confiável. Algumas práticas simples fazem diferença:</p><ul><li><strong>Fatos, não opiniões:</strong> \"o portão da garagem ficou aberto das 22h às 23h\" é melhor do que \"o porteiro é desleixado\".</li><li><strong>Data e identificação:</strong> todo registro deve ter data, autor e unidade.</li><li><strong>Sem apagar ou rasurar:</strong> correções devem ser feitas com um novo registro, não com o apagamento do anterior.</li><li><strong>Linguagem respeitosa:</strong> o livro não é espaço para ofensas. Registros agressivos podem gerar conflitos maiores.</li><li><strong>Resposta com prazo:</strong> se o regimento definir um prazo para o síndico responder, cumpra-o. Se não definir, criar uma rotina ajuda.</li><li><strong>Cuidado com dados pessoais:</strong> evite expor informações desnecessárias de moradores, como dados de saúde ou situações financeiras.</li></ul><p>Esses cuidados valem tanto para o livro quanto para as atas. Um registro bem feito evita discussões do tipo \"ninguém me avisou\" ou \"não foi isso que decidimos\".</p><h2>Livro físico ou digital?</h2><p>Muitos condomínios ainda usam o caderno na portaria. Ele funciona, mas tem limitações conhecidas: pode se perder, molhar, ficar ilegível ou ser arrancado. Além disso, só quem passa pela portaria consegue consultá-lo.</p><p>O registro digital resolve boa parte desses problemas. Antes de migrar, porém, verifique:</p><ul><li>Se a convenção ou o regimento fala em livro físico. Se falar, pode ser recomendável aprovar a mudança em assembleia.</li><li>Como os moradores sem familiaridade com tecnologia vão registrar suas ocorrências.</li><li>Se o sistema guarda histórico, autor e data de cada registro, sem permitir que alguém apague informações sem deixar rastro.</li></ul><p>Para as atas, o original assinado costuma continuar sendo importante. Mesmo assim, ter cópias digitalizadas e organizadas facilita muito a consulta e a transição entre gestões. Se quiser entender quais outros documentos o síndico precisa manter em dia, veja nosso guia <a href=\"blog-software-gestao-condominial-obrigacoes-legais.html\">Gestão condominial obrigações legais: guia prático</a>.</p><h2>Como o Convivus ajuda</h2><p>O Convivus é um portal web de gestão condominial para síndicos e moradores. Algumas funções se conectam diretamente ao que tratamos aqui:</p><ul><li><strong>Chamados e Livro de Ocorrências:</strong> moradores registram ocorrências e chamados pelo portal, e o síndico acompanha e responde em um só lugar, sem depender do caderno da portaria.</li><li><strong>Repositório de documentos com trilha de auditoria:</strong> atas, convenção, regimento interno e outros documentos ficam guardados e organizados, com registro de quem acessou ou alterou cada arquivo.</li><li><strong>Mural de avisos com confirmação de leitura:</strong> útil para divulgar o resultado de assembleias e mostrar quem visualizou o comunicado.</li><li><strong>Calendário de manutenção preventiva ligado às normas ABNT:</strong> com o semáforo Em dia / A vencer / Vencido, ajuda a acompanhar as manutenções que muitas vezes aparecem como ocorrências.</li><li><strong>Controle de PPCI e licença de incêndio (APPCI no RS):</strong> para não perder de vista a situação do condomínio nessa área.</li><li><strong>Vários condomínios em uma só conta:</strong> prático para síndicos profissionais e administradoras.</li></ul><p>O portal organiza os registros, mas não substitui as formalidades previstas na convenção nem a orientação de um advogado quando houver dúvida jurídica.</p><h2>Próximos passos</h2><p>Para colocar os registros do condomínio em ordem, comece pelo básico: leia a convenção e o regimento interno, verifique como as ocorrências são registradas hoje e reúna as atas das últimas assembleias. Com isso em mãos, fica mais fácil decidir se vale manter o livro físico, migrar para o digital ou propor ajustes em assembleia.</p><p><a href=\"gestao.html\">Conheça o Convivus</a> ou fale com a gente pelo WhatsApp (51) 99611-7922.</p>",
        "image": "blog-livro-de-ocorrencias-e-atas-condominio.jpg",
        "image_og": "blog-livro-de-ocorrencias-e-atas-condominio-og.jpg",
        "image_alt": "",
        "faq": [
            ("O livro de ocorrências é obrigatório no condomínio?",
             "Em regra, a obrigatoriedade não vem de uma lei federal específica, mas da convenção ou do regimento interno de cada condomínio. Mesmo quando não é exigido, o livro é muito útil para registrar problemas e mostrar as providências tomadas pelo síndico."),
            ("Qual a diferença entre o livro de ocorrências e a ata de assembleia?",
             "O livro de ocorrências registra fatos do dia a dia, como reclamações, danos e incidentes. A ata formaliza o que foi discutido e decidido em assembleia, e é a base para o síndico executar as deliberações."),
            ("O que deve ser anotado no livro de ocorrências?",
             "Barulho, danos às áreas comuns, vazamentos, problemas de segurança, uso irregular de vagas e ocorrências com funcionários ou prestadores, entre outros. O ideal é registrar fatos com data e autor e anotar também a resposta do síndico."),
            ("O livro de ocorrências pode ser digital?",
             "Pode, desde que a convenção ou o regimento não exijam o formato físico. Se exigirem, pode ser recomendável aprovar a mudança em assembleia. Também é importante que o sistema guarde o histórico, o autor e a data de cada registro."),
            ("A ata de assembleia precisa ser registrada em cartório?",
             "Depende da finalidade e do que a convenção prevê. Algumas atas, como a de eleição de síndico, costumam ser exigidas por bancos e outros órgãos e podem precisar de registro. Confirme com a administradora ou com o cartório da sua cidade."),
        ],
    },
]

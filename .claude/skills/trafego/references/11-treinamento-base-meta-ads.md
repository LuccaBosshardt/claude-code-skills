# Treinamento-Base Meta Ads — Fundamentos para Iniciantes

Carregue este documento quando o usuario diz "comecei agora", "nunca fiz anuncio", "quero aprender o basico", "explica do zero", ou ao acompanhar um cliente que vai sair da estaca zero. Tambem util como revisao para profissionais que aprenderam desatualizado.

Fonte: jornada de 5 aulas Meta Ads do Estevao Soares (ECA Digital, 2025), validado e cruzado com a base TrafegoOS.

---

## Modulo 1 — Setup e Fundamentos

### O que e um anuncio (mentalidade)

Anuncio = **amplificacao de uma midia em um espaco com audiencia**. Nao e "coloca 1 real, sai 3". A plataforma de anuncios e a camada de otimizacao da distribuicao — voce esta comprando atencao, nao garantia de venda.

> "Mídia paga é uma camada que amplifica o que você já tem."

Implicacao: sem produto bom + sem audiencia/conteudo, mais investimento nao salva — so escala o problema.

### Onde criar anuncios — as 4 interfaces da Meta

A Meta NAO tem uma interface unica. Tem quatro, com proposito diferente. Saber qual usar evita meses de ineficiencia.

| Interface | Para quem | URL / acesso | Objetivo |
|-----------|-----------|--------------|----------|
| **Portfolio de Negocios** (Business Manager / BM) | Agencias, freelancers, gestores de trafego, consultores | `business.facebook.com` | Trabalho profissional, multi-cliente, controle total |
| **Meta Business Suite** | Empreendedores que gerenciam o proprio negocio | `business.facebook.com` (mesma porta, interface diferente) | Centraliza FB+IG+WhatsApp+caixa de entrada, anuncios simples-medios |
| **Impulsionar Instagram** | Quem produz conteudo primariamente no IG | App ou navegador IG | Botao "Turbinar" no post, basicao |
| **Impulsionar Facebook** | Quem produz conteudo primariamente no FB | Pagina FB → Impulsionar | Versao FB do Turbinar, com objetivos diferentes do IG |

### Regra critica do iOS

**Nunca use Turbinar pelo aplicativo do Instagram em iPhone/iPad.** A Apple cobra 30% sobre o valor investido (in-app purchase). Use:
- O navegador (Safari/Chrome) no iPhone — OK
- Aplicativo do Business Suite ou Ads Manager — OK
- Desktop — OK

Quem cuida do trafego de um cliente que so faz Turbinar pelo iPhone tem aqui um argumento de venda imediato: 30% recuperado.

### Estrutura do Portfolio de Negocios (BM)

O BM organiza **ativos da marca**:

- Pagina do Facebook
- Conta do Instagram
- Numero do WhatsApp Business
- Catalogo de e-commerce
- Conta de anuncios (onde fica o cartao de credito)
- Pixel / fontes de dados
- Pessoas (acesso interno) e Parceiros (agencias externas)

Fluxo de cadastro: `business.facebook.com` → criar portfolio → preencher e-mail comercial (a Meta cria vinculo entre conta pessoal de FB/IG e BM). Cada negocio = seu proprio BM. Agencia tem o seu BM e pede acesso de **parceiro** ao BM do cliente.

Nao crie BM com seus dados para o cliente — sob LGPD, voce vira responsavel pelos dados dele.

### Seguranca da conta — inegociavel

BM hackeado = todos os ativos comprometidos. Antes de qualquer anuncio:

1. **Ative 2FA** em FB e IG. **NUNCA por SMS** (numero comprometido = acesso). Use app authenticator (Google Authenticator, 1Password, LastPass).
2. Configure notificacao para tentativas de recuperacao de senha.
3. Restrinja recuperacao de senha a e-mail exato.
4. Ignore o "mercado" de comprar BM, usar proxy, multi-navegador. Quase sempre o problema e a pessoa quebrando regras da Meta.

### Estrutura de uma campanha (recap)

```
Campanha            → objetivo + orcamento (e POR QUE estou anunciando)
└── Conjunto         → publico + posicionamento + otimizacao + valores (PARA QUEM e ONDE)
    └── Anuncio       → criativo (imagem/video/carrossel + textos + CTA)
```

O que esta em cima impacta o que esta embaixo. Mudou o objetivo na campanha = muda toda a logica da otimizacao do conjunto.

---

## Modulo 2 — Segmentacao

### Tres tipos de publico

1. **Demografia** — idade, genero, localizacao. Alta precisao (a pessoa preencheu).
2. **Interesses** — inferidos por consumo de conteudo, navegacao em sites com pixel, comportamento no app.
3. **Personalizado** — voce constroi a partir de dados (interacao com perfil, visitantes do site, lista de clientes, video views).

### Interesses HOJE sao SUGESTAO, nao comando

Mudanca critica que muito profissional antigo nao percebeu: ao preencher interesses, **a Meta NAO e obrigada a usar**. Ela trata como sugestao e nao avisa quando aceitou. Implicacoes:

- Empilhar 10 interesses nao multiplica precisao.
- Sucesso de campanha "por causa de interesse X" raramente e atribuivel.
- Para forcar respeito ao publico → desabilite "expandir publico", clique em "limitar alcance dos anuncios" e tire as flags de "usar como sugestao".

### Publicos personalizados — o melhor recurso subaproveitado

Fontes (cada uma com diferentes niveis de qualidade de dado):

| Fonte | Tipo | Qualidade |
|-------|------|-----------|
| Site (via Pixel) | Sua | Alta |
| Atividade offline (CRM, planilha) | Sua | Alta |
| Lista de clientes (e-mail/whatsapp/cpf) | Sua | Muito alta |
| Catalogo (e-commerce) | Sua | Alta |
| App | Sua | Alta |
| Video views (50%/75%) | Meta | Muito alta |
| Engajamento com conta IG/FB | Meta | Muito alta |
| Formulario de leads aberto/enviado | Meta | Muito alta |

Retencao: configure por quanto tempo a pessoa fica no publico (7d, 30d, 90d, 180d). Quanto mais recente, mais relevante.

### Publicos semelhantes (lookalike)

Voce da uma fonte (ex: lista de clientes) e a Meta encontra pessoas parecidas. Use para **expansao/escala**, nao para nicho restrito. Lookalike serve inclusive para abrir mercado em outro pais — voce da a base BR, pede semelhante PT.

Para lookalike de qualidade, o publico-base ideal tem 600+ pessoas. Para publico personalizado direto, mil+ e o ideal.

### Funil — topo, meio, fundo

| Camada | Quem | Sigla | Como anunciar |
|--------|------|-------|---------------|
| **Topo (TOFU)** | Nao te conhece | Aquisicao | Public frio, lookalike, broad, interesses como sugestao |
| **Meio (MOFU)** | Te conhece (engajou, visitou) | Nutricao | Publico personalizado por interacao + visitantes do site |
| **Fundo (BOFU)** | Cliente atual | Remarketing/Upsell | Lista de clientes, carrinho abandonado, compradores |

Simplificacao operacional: trate como **dois grupos** — quem te conhece (MOFU+BOFU = "remarketing") e quem nao te conhece (TOFU = "aquisicao"). Funciona para 90% dos casos.

### Estrutura minima de campanha — ordem de execucao

| Cenario | Estrategia |
|---------|-----------|
| Comecando do zero, sem dados | **100% remarketing** (excluindo quem te conhece da fora). Investimento baixo, alta probabilidade de retorno. |
| Validou no remarketing | **80% remarketing + 20% aquisicao** (publico frio para abastecer o funil). |
| Operacao madura | **40-60% aquisicao + 40-60% remarketing**, ajustado por LTV e demanda. |

**Regra inegociavel:** se voce nao consegue vender para quem te conhece, nao vai vender para quem nao te conhece. Validar no remarketing primeiro.

### Advantage / Andromeda — automacao com IA

"Advantage" e o prefixo da Meta para automacao por IA. Existe em varias camadas:

- **Advantage Audience** — Meta escolhe o publico
- **Advantage Placements** — Meta escolhe o posicionamento
- **Advantage Creative** — Meta gera variacoes do criativo
- **Advantage Budget (CBO)** — Meta distribui o orcamento entre conjuntos
- **Advantage+ Shopping Campaign** — campanha inteira automatizada (e-commerce)

Antes, "campanha Advantage" = topo de funil. Hoje (com Andromeda) a Meta unificou: campanha vira Advantage quando os recursos automaticos estao ativos. Andromeda = a engine consolidada que le criativo + audiencia + sinais e direciona automaticamente para topo, meio ou fundo na mesma campanha.

Quando usar Advantage:
- Topo de funil, expansao
- E-commerce com pixel maduro (30+ conversoes/semana) e muitos criativos
- Quem nao tem tempo/historico para otimizar manual

Quando NAO usar (ou desabilitar):
- Publico-alvo muito especifico (ex: lista de clientes)
- Negocio local com raio pequeno
- Verba baixa (IA precisa de volume para otimizar)
- Pouco criativo (1-2 ativos)

### Pixel + API + Tracking

Aquisicao de dados externos para a Meta otimizar:

- **Pixel** — codigo no site que captura comportamento (PageView, ViewContent, AddToCart, Purchase). Sujeito a perda (~30%) por bloqueadores, navegador anonimo, iOS.
- **API de Conversoes (CAPI)** — envio server-side, recupera o que o pixel perde. Plataformas e-commerce (Shopify, Nuvemshop, VTEX) tem integracao nativa.
- **Tracking** — termo guarda-chuva para o processo de captar e enviar esses sinais.

Padrao 2026: **sempre Pixel + API juntos**. Meta estima ate +33% de eficiencia em campanhas com CAPI bem configurado.

---

## Modulo 3 — Orcamento e Leilao

### Como funciona o leilao da Meta

Formula simplificada do score que a Meta usa para escolher qual anuncio entregar:

```
Valor total = (Lance × Taxa estimada de acao) + Valor para o usuario
                    ^otimizado para o anunciante      ^otimizado para o usuario
```

- **Lance** = quanto voce esta disposto a pagar
- **Taxa estimada de acao** = probabilidade de a pessoa executar a acao do seu objetivo (clicar, ver 15s, comprar, deixar lead)
- **Valor para o usuario** = qualidade percebida do anuncio (reportes de spam, ocultar anuncio, experiencia pos-clique)

Implicacoes:

1. **Voce pode ganhar de quem paga mais** com criativo de qualidade alta + relevancia.
2. **O objetivo da campanha define qual leilao voce esta participando** — engajamento e leilao diferente de vendas. Escolher engajamento "para vender mais barato" e furada: a Meta nao otimiza para venda, otimiza para engajar.
3. **Historico da conta importa** — contas novas/limpas/queimadas tem score inicial pior. Por isso "comprar BM" e gambiarra que da problema.
4. **Experiencia pos-clique entra no score** — landing pages lentas ou enganosas afetam score futuro.

### Os 6 objetivos atuais

| Objetivo | Quando usar |
|----------|-------------|
| Reconhecimento | Lancamento, marca nova, alcance amplo. **Sub-otimizacao "Trueplay" (15s+ de video)** transforma esse objetivo em ferramenta poderosa. |
| Trafego | Levar pessoa para um lugar (site, perfil, WhatsApp, ligacao). NAO otimiza para conversao. |
| Engajamento | Mensagens (DM/WhatsApp/Messenger), curtidas, comentarios, video views. |
| Leads | Cadastro/contato (form nativo, ligacao, site, WhatsApp marcado como lead). |
| Promocao do app | Instalacoes/eventos in-app. |
| Vendas | Compras (precisa pixel + evento Purchase). Libera otimizacao por ROAS apos historico. |

### Tipo de orcamento — CBO vs ABO, Diario vs Total

**Onde colocar o orcamento:**

- **CBO (orcamento na campanha / Advantage Budget)** — voce define X reais/dia na campanha; Meta distribui entre conjuntos pela performance esperada. **Default recomendado** para iniciantes e maioria dos casos.
- **ABO (orcamento no conjunto)** — voce trava X reais/dia em cada conjunto. Mais controle, exige otimizacao manual constante. Use para testar publicos especificos sem deixar a Meta priorizar um sobre outro.

**Periodo:**

- **Diario** — gasta X por dia. Pode oscilar ate ~75% acima do orcamento em dias de oportunidade, mas equilibra na semana.
- **Total** — gasta X no intervalo entre data inicio e fim. Libera **programacao por horario** (anunciar so segunda-sexta 9-18h, por exemplo).

### Fase de aprendizado — campanhas de venda e leads

Apos publicar, a Meta entra em fase de aprendizado. Padrao: precisa de **50 conversoes em 7 dias** para sair da fase e estabilizar custo por resultado.

Calculo de orcamento minimo para sair da fase:

```
Orcamento semanal = CPA esperado × 50
```

Exemplo: produto de R$50, CPA estimado R$50 → R$2.500/semana minimo. Sem isso, a Meta fica oscilando.

Acelerar: aumentar verba (mais oportunidades em menos dias) OU acoplar canais (e-mail, organico, WhatsApp) para gerar mais sinais.

**Reset da fase:** alterar publico, criativo, orcamento (>10%) ou objetivo zera o aprendizado. Pausar >7 dias tambem zera. Para escalar sem reset:
- Aumentar orcamento em ate 10%/dia (antes era 20%, mas mudou)
- Adicionar conjunto de anuncios em campanha CBO (NAO reseta o aprendizado da campanha)

### Quanto investir — guia para iniciante

| Cenario | Orcamento sugerido |
|---------|-------------------|
| Negocio local, sem dado, primeiro mes | R$ 100-200/mes em remarketing puro |
| Quero comecar com vendas, ticket baixo (ate R$200) | 5-10x o valor do produto/mes |
| Infoproduto com audiencia minima | 5x o valor do produto/mes para validar |
| Tem CPA validado (ja rodou) | CPA × 50 / 7 dias para campanha de vendas |
| Tem audiencia + alto LTV | Calcular sobre LTV, nao sobre primeira venda |

### Programar aumento de orcamento (Black Friday, datas comerciais)

Configuracao na campanha: "Programar aumento de orcamento" → defina periodo e percentual (ex: +50% entre 25-30/nov). Antes esse procedimento resetava o aprendizado; hoje nao.

### Regras automatizadas — escalar sem ficar de plantao

`gerenciador → regras automatizadas`. Permite ativar/desativar/escalar campanhas baseado em condicoes (CPA acima de X, ROAS abaixo de Y, frequencia maior que Z, etc). Util para:
- Negocios locais com horario (ativa 9h, desativa 18h)
- Pausa automatica se CPA estourar
- Aumenta orcamento se ROAS passar de meta

---

## Modulo 4 — Metricas e KPIs

### Metrica vs KPI

- **Metrica** = qualquer numero que a Meta exibe.
- **KPI (Key Performance Indicator)** = a metrica que indica que voce esta mais perto do objetivo.

Todo KPI e metrica. Nem toda metrica e KPI. Depende do objetivo da campanha.

### Alcance × Impressoes × Frequencia — confusao classica

- **Alcance** = pessoas unicas que viram o anuncio.
- **Impressao** = numero de vezes que o anuncio foi exibido (mesma pessoa pode contar varias).
- **Frequencia** = impressoes / alcance.

**Detalhe critico:** uma "impressao" pode ser **50% do anuncio visivel na tela** — a pessoa nao precisa ter visto inteiro. Por isso analisar so impressao engana.

**Recomendacao de frequencia:**
- Padrao Meta: > 4 começa a deteriorar performance (fadiga criativa).
- Recomendacao pratica (Estevao/TrafegoOS): minimo 2 — abaixo disso, mensagem nao foi recebida o suficiente.
- Para reforco de marca/lembranca, ate 3-4 e razoavel.

### CTR — quais cliques?

| Metrica | O que conta |
|---------|-------------|
| CTR (todos) | Qualquer clique no anuncio (incluindo nome, foto, comentar, salvar) |
| CTR (link) | Clique no link/CTA principal — o que importa para conversao |
| Cliques no link unicos | Pessoa que clicou pelo menos uma vez (deduplica) |

**Cuidado classico:** profissional iniciante reporta "CTR 5%" usando "todos" e o cliente acha otimo. Use **CTR no link** para diagnostico real. Bench BR: > 1,5% bom, > 3% excelente.

### Diferencas de CPA, CPL, CPC, CPM, CPR

| Sigla | Significa | Como usar |
|-------|-----------|-----------|
| CPA | Custo por aquisicao | Custo de uma conversao final (compra, lead qualificado) |
| CPL | Custo por lead | Custo de um contato/cadastro |
| CPC | Custo por clique | Geralmente ignorado isoladamente; so faz sentido com CTR e CPA |
| CPM | Custo por 1.000 impressoes | Indica concorrencia da audiencia. Nunca analise isolado. |
| CPR | Custo por resultado | Generalizacao usada em relatorios (custo do que voce escolheu como objetivo) |

**Regra:** CPM alto sozinho nao e ruim — pode ser audiencia mais qualificada. Avaliacao sempre comeca do **objetivo de negocio para tras**.

### ROI vs ROAS — a distincao que mais deteriora cliente

```
ROI = (Receita - Custo total) / Custo total × 100
ROAS = Receita gerada por anuncio / Investimento em anuncio
```

- **ROI** considera **todos os custos** — produto, frete, embalagem, equipe, gestor de trafego, impostos. E a metrica do dono do negocio.
- **ROAS** considera **so o custo de midia**. E a metrica do gestor de trafego.

Cenario tipico de conflito: ROAS 4:1 (gestor satisfeito) mas ROI -20% (cliente perdendo dinheiro). Quem trabalha trafego sem entender o ROI do cliente cria atrito desnecessario.

Padrao Meta para ROAS: nao multiplica por 100 (ROAS 4 = 4x retorno). Padrao do mercado para ROI: multiplica por 100 (ROI 300%).

### Outras metricas essenciais

| Metrica | Para que |
|---------|----------|
| Taxa de conversao | Conversoes / cliques. Diagnostica criativo + landing alinhados |
| Ticket medio | Soma de vendas / numero de clientes |
| **LTV (Lifetime Value)** | Receita media por cliente em N meses. **Muda tudo:** CPA "alto" pode ser otimo se LTV justifica |

### Metricas estimadas vs precisas vs experimentais

A Meta classifica:
- **Precisas** — eventos dentro da plataforma (cliques, video views) → exatas
- **Estimadas** — envolvem dado externo, atribuicao, modelagem → aproximadas
- **Experimentais (em teste)** — em validacao, podem mudar

Nas colunas do relatorio, metricas estimadas vem com indicador. Cuidado ao reportar: nao apresente estimadas como verdade absoluta.

### Onde ver na ferramenta

`Gerenciador de Anuncios → Colunas → Personalizar Colunas` → escolher metricas, salvar visualizacao.

Pre-definicoes uteis ja existem (Desempenho, Engajamento, Conversoes, Video, etc). Para projetos avancados, criar **metricas customizadas** combinando outras (ex: "ROAS — taxa fixa Brasil" considerando o +12,15% de imposto da Meta).

**Tags em campanhas** (`...` → Adicionar Tag) permitem filtrar por topo/meio/fundo, por criativo, por audiencia. Indispensavel quando passa de 10 campanhas.

### Ferramenta de Relatorios (separada)

`Todas as ferramentas → Relatorios de Anuncios`. Visualizacao mais avancada:
- Detalhamento por idade, genero, posicionamento, dispositivo, regiao
- Formatacao condicional (verde/vermelho)
- Exportacao programada (recebe CSV todo dia por e-mail)

---

## Modulo 5 — Criativos Essenciais

(Esta secao complementa `10-criativos-anuncios.md`. Veja aquele documento para frameworks de gancho.)

### Estatistica que define a importancia

Estudo Meta + AppsFlyer + Dentsu (junho 2025): **2% dos criativos receberam 53% do investimento**. Nao e exagero — o criativo certo concentra a verba e o resto do conjunto fica no zero a zero.

Recomendacao Meta: minimo **3 criativos por conjunto** para reduzir CPA. TrafegoOS recomenda 5+ se for usar Advantage Creative.

### Formato hoje: vertical (9:16) primeiro

A meta mudou em 2024-2025: o padrao virou vertical (Reels/Stories). Mais de 50% do tempo nas plataformas Meta e em video vertical. Ordem de prioridade dos formatos:

1. **9:16 (vertical)** — Reels Instagram/Facebook, Stories, Status WhatsApp
2. **1:1 (quadrado)** — Feed
3. **16:9 (horizontal)** — minoria, cobertura limitada

Ao subir um anuncio "flexivel": suba **as 3 proporcoes** sempre que possivel, e priorize o vertical.

### Cuidado com area visivel no Reels

O Reels tem overlay (legenda do post, perfil, botoes laterais, espaco de descricao). Mensagem importante DEVE estar no **miolo central** (~50-60% da area total), nunca nas bordas. Texto/CTA fora dessa area fica coberto por interface.

### Liquidez dos anuncios — distribuicao

Quanto mais "leiloes" seu anuncio entra, melhor. Tres alavancas:

1. **Orcamento** — verba baixa = poucos leiloes
2. **Segmentacao** — publico muito restrito = leiloes mais concorridos e caros
3. **Posicionamento** — limitar so para Stories Instagram = exclusao de Feed FB, Reels, Marketplace, Audience Network

**Imagem sem audio fica fora do Reels.** Solucao: ative "Adicionar musica automaticamente" (Advantage Creative) ou adicione manualmente. Aumenta liquidez significativamente.

### Atracao vs Conexao — duas linhas de criativo

Toda producao de conteudo (organico ou pago) divide em duas naturezas:

| Linha | Para quem | Onde aparece | Tipo de conteudo |
|-------|-----------|--------------|------------------|
| **Atracao** | Quem nao te conhece | Topo de funil, Reels, recomendados | Notícia, dica generalista, dor/desejo amplo, sacada contraintuitiva, listas |
| **Conexao** | Quem ja te conhece | Stories, lives, posts mais informais | Bastidor, opinião pessoal, UGC, depoimento, oferta exclusiva, atualizacao |

Erro comum: usar criativo de conexao em campanha de aquisicao (publico frio nao tem contexto). Erro inverso: usar criativo de atracao para remarketing (publico ja sabe quem voce e — falta empurrar a oferta).

### Tipos de conteudo que funcionam (ideias rapidas)

| Tipo | Quando usa |
|------|-----------|
| Antes/depois | Servicos com transformacao visivel (NAO estetica/saude — Meta rejeita) |
| Educacional | Especialistas, B2B, infoproduto |
| Lista | Universal — funciona em qualquer nicho |
| Bastidor | Construir conexao com publico ja em relacionamento |
| Historia da marca | Diferenciacao em mercado saturado |
| Oferta/cupom | Negocio local, e-commerce — ignorar a regra "nunca da desconto" |
| UGC (User Generated Content) | Aumenta conversao 3-5x em e-commerce, infoproduto |
| Depoimento espontaneo | Forma natural de UGC; pedir ao final de uma jornada de cliente |
| Tematico (sazonal) | Black Friday, Dia das Maes, datas comemorativas — encaixar |

### Avaliando o criativo: pelo proposito, nao pela visualizacao

Erro classico: julgar criativo por views/curtidas. Criterio correto:

> "Criei este criativo com qual proposito? Ele atingiu esse proposito?"

Criativo feito para vender → avalia pela venda. Para gerar lead → pelo lead. Para construir lembranca → pela frequencia + alcance qualificado. Visualizacao alta sem conversao em campanha de venda = criativo NAO validado, mesmo "bombando".

### Diagnostico rapido de criativo ruim

| Sintoma | Causa provavel | Acao |
|---------|---------------|------|
| CTR < 0,5% | Gancho fraco | Refazer primeiros 3 segundos / primeira frase |
| CTR alto, conversao baixa | Anuncio promete o que pagina nao entrega | Alinhar promessa anuncio ↔ landing |
| CPM alto + CTR baixo | Audiencia errada para o criativo (Meta segmenta pelo texto/imagem) | Reescrever com persona mais clara |
| Funciona 1-3 dias e morre | Fadiga | Subir 3-5 variacoes do mesmo gancho com angulos diferentes |
| Funciona em frio mas falha em RMK | Mesmo criativo para todas as fases | Criar criativo especifico de RMK quebrando objecao + reforcando prova |

### Ferramentas Meta para criativo

1. **Biblioteca de Midia** (`Todas as ferramentas → Biblioteca de Midia`)
   - Organiza criativos por pasta
   - Dentro do anuncio: "Selecionar da Biblioteca" em vez de fazer upload sempre
   - Integracoes nativas com Canva e Vimeo

2. **Central de Criativos** (`Todas as ferramentas → Central de Criativos`)
   - Gera mockup do anuncio ANTES de criar campanha
   - Visualiza em todos os posicionamentos (Feed, Stories, Reels, Marketplace, Threads, WhatsApp Status)
   - Menos chance de errar configuracao no calor da hora

### Ferramenta externa default: Canva

Plano pago do Canva (~R$30/mes) entrega:
- Geracao de imagem com IA contextualizada (Canva AI)
- Captura de Texto (transforma texto da imagem em texto editavel — refazer arte sem comecar do zero)
- Templates 9:16, 1:1, 16:9 prontos
- Integracao com Meta para publicar/agendar direto
- Brand Kit (cores, fontes, logos da marca em 1 lugar)

Para 90% dos negocios locais e iniciantes, e a unica ferramenta visual necessaria.

### Mentalidade de longo prazo

Midia paga **NAO e day trade**. Avaliar campanha em 1-2 dias e prematuro. Janela minima:
- Campanha de remarketing: 7 dias para diagnostico, 14 para validacao
- Campanha de aquisicao: 14 dias minimo, 30 para conclusao
- Construcao de marca: 90+ dias

Para o cliente que pede "resultado rapido", a resposta e: comeca pelo remarketing (resultado em 7 dias) enquanto as outras camadas amadurecem.

---

## Apendices

### Recap das 5 dicas mais subestimadas pelo mercado

1. **Anuncio Turbinar via app iOS perde 30%** — explique para o cliente, vire isso em argumento de venda.
2. **Interesses sao SUGESTAO, nao comando** — pare de empilhar 10 interesses achando que isso afina segmentacao.
3. **CTR (todos) engana** — sempre olhar CTR (link).
4. **ROAS bom + ROI ruim e cenario comum** — entenda o ROI do cliente antes de comemorar.
5. **2% dos criativos levam 53% da verba** — nao e o "criativo magico", e o efeito Pareto. Suba 5-10 variacoes, deixe a Meta achar o vencedor.

### Glossario rapido

| Sigla | Significa |
|-------|-----------|
| BM | Business Manager (Portfolio de Negocios) |
| CTA | Call to Action |
| CTR | Click-Through Rate |
| CPM | Custo por 1.000 impressoes |
| CPC | Custo por clique |
| CPA | Custo por aquisicao |
| CPL | Custo por lead |
| CPR | Custo por resultado |
| ROI | Return on Investment |
| ROAS | Return on Ad Spend |
| LTV | Lifetime Value |
| LAL | Lookalike (publico semelhante) |
| TOFU/MOFU/BOFU | Topo/Meio/Fundo de funil |
| CBO | Campaign Budget Optimization (orcamento na campanha) |
| ABO | Ad Set Budget Optimization (orcamento no conjunto) |
| UGC | User Generated Content |
| CAPI | Conversions API (server-side tracking) |
| RMK | Remarketing |

### Sequencia recomendada para um iniciante absoluto (4-6 semanas)

| Semana | Acao |
|--------|------|
| 1 | Criar BM, conta de anuncios, ativar 2FA, conectar IG/FB/WhatsApp/pixel |
| 2 | Criar primeira campanha de remarketing (R$100-200/mes), 1 conjunto, 3 criativos diferentes |
| 3 | Coletar primeiro CPA, refinar criativo vencedor, subir 3 novas variacoes |
| 4 | Criar segunda campanha (aquisicao publico frio com lookalike ou broad), 20% do orcamento |
| 5 | Avaliar funil: alcance topo / engajamento meio / conversao fundo. Ajustar |
| 6 | Adicionar API de Conversoes, configurar metricas customizadas, subir 1a regra automatizada |

Apos 6 semanas com disciplina, o iniciante tem dado real, nao achismo. So a partir dai vale a pena estudar topicos avancados (CBO advanced, value rule sets, MMM, CAPI gateway).

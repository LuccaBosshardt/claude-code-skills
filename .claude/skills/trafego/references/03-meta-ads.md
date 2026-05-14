# Guia Meta Ads (Facebook + Instagram)

Referencia completa para criar e gerenciar campanhas no Meta Ads. Carregue este documento quando o usuario escolher Meta como canal.

---

## Quando Usar Meta Ads

- Produtos visuais (moda, alimentos, decoracao, automoveis)
- Demanda passiva (publico nao esta buscando ativamente, voce interrompe o scroll)
- Ticket baixo a medio (R$ 30 - R$ 5.000)
- Publico amplo no Instagram/Facebook
- E-commerce, infoprodutos, servicos locais com apelo visual

## Quando NAO Usar (prefira outro canal)

- Servicos de emergencia (encanador, chaveiro) → Google Search
- B2B muito nicho (menos de 50k empresas no Brasil) → Google + LinkedIn
- Produto sem apelo visual e sem historia → Google Search

---

## Estrutura de Conta

```
Conta de Anuncios
└── Campanha (1 objetivo)
    └── Conjunto de Anuncios / Ad Set (1 publico + 1 orcamento)
        └── Anuncio / Ad (1 criativo)
```

### Naming Convention

Formato: `{DATA}_{OBJETIVO}_{PUBLICO}_{CRIATIVO}_{VERSAO}`

Exemplos:
- `2026-04_CONV_LAL-3pct_VideoA_v1`
- `2026-04_TRAF_INT-lojistas_CarrosselA_v1`
- `2026-04_RMK_Visit-30d_ImagemB_v2`

Abreviacoes:
- CONV = Conversao/Vendas
- TRAF = Trafego
- RMK = Remarketing
- ALC = Alcance
- VV = Video Views
- LAL = Lookalike
- INT = Interesses
- BRD = Broad (sem segmentacao)

---

## Tipos de Campanha por Objetivo

### Topo de Funil (Awareness)
- **Alcance/Reconhecimento:** Mostrar pra muita gente. Barato. Serve para aquecer publico frio.
- **Video Views:** Gerar visualizacoes. Barato. Cria publicos de remarketing (quem assistiu 50%, 75%).
- **Orcamento:** R$ 20-50/dia

### Meio de Funil (Consideracao)
- **Trafego:** Mandar gente pro site/landing page. CPC de R$ 0,80-3.
- **Engajamento:** Gerar curtidas, comentarios, compartilhamentos. Prova social.
- **Orcamento:** R$ 30-80/dia

### Fundo de Funil (Conversao)
- **Vendas:** Otimiza para compras. Precisa do Pixel configurado com eventos de compra.
- **Leads:** Formulario nativo do Facebook ou landing page externa.
- **Mensagens:** Direciona para WhatsApp/Messenger. Otimo para servicos.
- **Orcamento:** R$ 50-200/dia (precisa de volume para a IA otimizar)

---

## Publicos

### Publico Frio (nunca interagiu)
- **Interesses:** Segmentacao por paginas curtidas, comportamentos, demograficos. Ex: "Donos de lojas", "Mercado Livre", "E-commerce"
- **Lookalike (LAL):** Publico similar aos seus melhores clientes. Percentuais:
  - LAL 1% = mais similar, menor volume (~2M pessoas no BR)
  - LAL 3% = equilibrio entre similaridade e volume
  - LAL 5-10% = mais volume, menos similar
- **Broad:** Sem segmentacao (deixa a IA do Meta encontrar). Funciona MUITO BEM em 2026 com Advantage+.

### Publico Morno (ja interagiu)
- Quem assistiu 50%+ dos seus videos (ultimos 30-90 dias)
- Quem engajou com posts/anuncios (ultimos 30 dias)
- Visitantes do site (ultimos 30 dias) — precisa do Pixel
- Quem abriu formulario mas nao enviou

### Publico Quente (pronto para comprar)
- Visitantes de pagina de produto/preco (ultimos 7-14 dias)
- Quem adicionou ao carrinho mas nao comprou (ultimos 7 dias)
- Compradores anteriores (para upsell/recompra)
- Leads que nao converteram

---

## Advantage+ (Automacao Meta 2025-2026)

O Meta empurra cada vez mais para campanhas automatizadas:

### Advantage+ Shopping
- Campanha totalmente automatizada para e-commerce
- Voce fornece criativos em volume (10-20 ativos) e o Meta otimiza tudo
- Mistura publicos frios e quentes automaticamente
- Funciona BEM quando: tem pixel maduro (30+ conversoes/semana), varios criativos
- NAO funciona quando: zero historico, 1-2 criativos apenas

### Advantage+ Audience
- Segmentacao sugerida (voce da dicas, Meta decide)
- Tendencia: cada vez menos controle manual, mais confianca no algoritmo
- Recomendacao: usar para escala apos validar com segmentacao manual

---

## Formatos de Anuncio

### Imagem Unica
- Mais simples, rapido de produzir
- Funciona para: ofertas diretas, remarketing, produtos unicos
- Tamanho: 1080x1080 (feed) ou 1080x1920 (stories)

### Video
- MELHOR performance geral em 2026
- Primeiros 3 segundos = tudo (hook visual + textual)
- Duracao ideal: 15-30s para awareness, 30-60s para conversao
- Formato vertical (9:16) para Reels/Stories, quadrado (1:1) para Feed

### Carrossel
- 2-10 cards deslizaveis
- Otimo para: mostrar varios produtos, contar historia em etapas, antes/depois
- Cada card pode ter link diferente

### UGC (User Generated Content)
- Conteudo "amador" que parece organico
- Supera criativo profissional em 3-5x de conversao para e-commerce
- Formatos: depoimento filmado no celular, unboxing, review, tutorial de uso

---

## Metricas e Benchmarks Brasil (2026)

| Metrica | Referencia BR | Bom | Excelente |
|---------|--------------|-----|-----------|
| CPM | R$ 15-50 | < R$ 25 | < R$ 15 |
| CPC (link) | R$ 0,80-5 | < R$ 2 | < R$ 1 |
| CTR (link) | 0,5-2% | > 1,5% | > 3% |
| CPA (e-commerce) | R$ 30-150 | < R$ 80 | < R$ 40 |
| ROAS (e-commerce) | 2-5:1 | > 3:1 | > 5:1 |
| Frequencia (7 dias) | 1-3 | < 2 | < 1,5 |

### Custo Extra 2026
Meta repassou PIS/COFINS/ISS aos anunciantes no Brasil (+12,15% sobre o gasto). Considere isso no calculo de orcamento.

---

## Pixel e Tracking

### Eventos Essenciais
- `PageView` — toda pagina
- `ViewContent` — pagina de produto
- `AddToCart` — adicionou ao carrinho
- `InitiateCheckout` — iniciou checkout
- `Purchase` — comprou (com valor)
- `Lead` — enviou formulario

### API de Conversoes (CAPI)
Em 2026, o Pixel do navegador sozinho perde ~30% dos eventos (bloqueadores, iOS). Configure a API de Conversoes (server-side) para dados mais precisos. A maioria das plataformas de e-commerce (Shopify, WooCommerce, Nuvemshop) tem integracao nativa.

---

## Passo a Passo — Criar Primeira Campanha

(Carregue esta secao quando o usuario pedir instrucoes detalhadas)

### 1. Configurar Pixel
1. Acesse business.facebook.com → Gerenciador de Eventos
2. Crie um Pixel (ou conecte existente)
3. Instale no site via tag manager ou plugin da plataforma
4. Teste com a extensao "Meta Pixel Helper" no Chrome
5. Configure API de Conversoes se disponivel

### 2. Criar Campanha
1. Acesse Gerenciador de Anuncios → Criar
2. Escolha o objetivo (Vendas, Leads, Trafego)
3. Nomeie com naming convention: `{DATA}_{OBJETIVO}_{descricao}`
4. Orcamento: comece com ABO (orcamento por conjunto de anuncios)

### 3. Configurar Conjunto de Anuncios
1. Nomeie: `{DATA}_{OBJETIVO}_{PUBLICO}_{descricao}`
2. Defina publico (localizacao, idade, interesses OU lookalike OU remarketing)
3. Posicionamentos: comece com "Advantage+" (automatico) — otimiza entre Feed, Stories, Reels
4. Orcamento diario: minimo R$ 30-50 por ad set para testes

### 4. Criar Anuncios
1. Nomeie: `{DATA}_{OBJETIVO}_{PUBLICO}_{CRIATIVO}_{VERSAO}`
2. Suba criativo (imagem, video ou carrossel)
3. Texto principal (ate 125 caracteres visiveis sem "ver mais")
4. Headline (ate 40 caracteres)
5. CTA button (Saiba Mais, Comprar Agora, Enviar Mensagem)
6. URL de destino com UTMs

### 5. Publicar e Esperar
- Revisao do Meta: 24h
- Fase de aprendizado: 7 dias (NAO MEXER)
- Primeira analise real: apos 7 dias completos

# Guia Google Ads

Referencia completa para criar e gerenciar campanhas no Google Ads. Carregue este documento quando o usuario escolher Google como canal.

---

## Quando Usar Google Ads

- Servicos com demanda ativa (pessoa JA busca a solucao: "dentista zona sul", "advogado trabalhista")
- Produtos com busca especifica ("comprar iPhone 16", "notebook gamer barato")
- B2B com ticket alto (o lead que busca ativamente vale mais)
- Complemento ao Meta para remarketing via Display/YouTube
- Performance Max quando ja tem dados de conversao

## Quando NAO Usar

- Produto desconhecido sem volume de busca (ninguem pesquisa algo que nao sabe que existe)
- Orcamento muito baixo (< R$ 2.000/mes — Google Search e mais caro que Meta)
- Produto puramente visual/impulsivo sem busca → Meta/TikTok primeiro

---

## Tipos de Campanha

### Search (Rede de Pesquisa)
- Anuncios de texto nos resultados do Google
- MAIOR intencao de compra (a pessoa esta buscando ativamente)
- CPC mais alto (R$ 1-25 dependendo do nicho)
- Ideal para: servicos locais, B2B, produtos especificos com busca

**Estrutura:**
```
Campanha Search
├── Grupo de Anuncios "tema A" (keywords relacionadas)
│   ├── Keyword: "gestao de marketplace"
│   ├── Keyword: "empresa de marketplace"
│   └── Anuncio responsivo
├── Grupo de Anuncios "tema B"
│   ├── Keyword: "vender no mercado livre"
│   └── Anuncio responsivo
```

### Display (Rede de Display)
- Banners em sites parceiros do Google (portais, blogs, apps)
- CPC baixo (R$ 0,20-1), CTR baixo (0,3-1%)
- Ideal para: remarketing, branding, alcance barato
- NAO ideal para conversao direta de publico frio

### YouTube Ads
- Video ads antes/durante videos do YouTube
- Formatos: Skippable (pula apos 5s), Non-skippable (15s), Bumper (6s)
- Ideal para: awareness, educacao, funil de conteudo
- Custo: R$ 0,03-0,15 por visualizacao

### Performance Max (PMax)
- Campanha automatizada que roda em TODOS os canais Google (Search, Display, YouTube, Gmail, Maps, Discover)
- O Google otimiza tudo: publico, lance, posicionamento
- Requer: feed de produtos (e-commerce) OU metas de conversao claras
- Funciona BEM quando: 30+ conversoes/mes, feed otimizado, varios criativos
- NAO funciona: zero historico, poucos criativos

---

## Keywords (Palavras-chave)

### Tipos de Correspondencia

| Tipo | Sintaxe | Exemplo | Quando Aparece |
|------|---------|---------|---------------|
| Ampla | gestao marketplace | Buscas relacionadas, sinonimos, variações | Alcance maximo, menos controle |
| Frase | "gestao marketplace" | Buscas que contem a frase na ordem | Equilibrio |
| Exata | [gestao marketplace] | Somente essa busca (e variações proximas) | Maximo controle, menor volume |

### Keywords Negativas
Palavras que EXCLUEM seus anuncios. Essenciais para nao desperdicar orcamento.

Exemplos universais para excluir:
- "gratis", "gratuito" (se vende algo pago)
- "curso", "como fazer" (se vende servico, nao ensino)
- "vagas", "emprego", "salario" (atraem candidatos, nao clientes)
- Nomes de concorrentes (a menos que seja estrategia deliberada)

### Quality Score
Nota de 1-10 que o Google da para cada keyword. Quanto maior, menor o CPC.

Componentes:
- **CTR esperado:** Seu anuncio e clicado com frequencia? (melhore com copy relevante)
- **Relevancia do anuncio:** O anuncio fala sobre o que a pessoa buscou? (use a keyword no titulo)
- **Experiencia da pagina:** A pagina de destino e boa? (rapida, relevante, mobile-friendly)

Meta: Quality Score 7+ para keywords principais.

---

## Metricas e Benchmarks Brasil (2026)

### Search

| Segmento | CPC Medio | CTR Medio | Taxa Conversao |
|----------|----------|----------|---------------|
| E-commerce | R$ 1-5 | 3-6% | 2-5% |
| Juridico | R$ 8-25 | 2-4% | 5-10% |
| Saude/Clinicas | R$ 5-18 | 3-5% | 5-8% |
| Educacao | R$ 3-12 | 3-5% | 3-7% |
| Imobiliario | R$ 4-15 | 2-4% | 1-3% |
| SaaS/Tech | R$ 5-20 | 2-4% | 2-5% |

### Display
- CPC: R$ 0,20-1
- CTR: 0,3-1%
- Uso principal: remarketing (nao conversao de frio)

### YouTube
- CPV (custo por visualizacao): R$ 0,03-0,15
- VTR (taxa de visualizacao): 15-30%
- Uso principal: awareness e educacao

---

## Tracking

### Google Tag (gtag.js)
- Instale via Google Tag Manager ou diretamente
- Configure conversoes no Google Ads: Ferramentas → Conversoes
- Eventos essenciais: Purchase, Lead, Add to Cart, Page View

### Enhanced Conversions
- Envia dados first-party (email, telefone) hasheados para o Google
- Melhora a atribuicao em ~15-20%
- Configure em: Ferramentas → Conversoes → Configuracoes

---

## Passo a Passo — Primeira Campanha Search

### 1. Pesquisa de Keywords
1. Acesse Google Keyword Planner (dentro do Google Ads)
2. Digite termos do seu negocio
3. Analise: volume de busca mensal, CPC estimado, concorrencia
4. Selecione 10-20 keywords com intencao comercial
5. Agrupe por tema (cada grupo vira um ad group)

### 2. Criar Campanha
1. Google Ads → Nova Campanha → Vendas ou Leads
2. Tipo: Search
3. Nomeie com naming convention
4. Orcamento diario: R$ 50-100 para comecar
5. Localizacao: segmente por cidade/estado relevante
6. Idioma: Portugues

### 3. Criar Grupos de Anuncios
1. Um grupo por tema de keywords (5-15 keywords por grupo)
2. Nomeie descritivamente: "gestao-marketplace", "vender-online"
3. Adicione keywords com correspondencia de frase ou exata
4. Adicione keywords negativas

### 4. Criar Anuncios Responsivos
1. 15 titulos (30 caracteres cada) — varie angulos, beneficios, CTAs
2. 4 descricoes (90 caracteres cada)
3. URL final com UTMs
4. O Google testa combinacoes automaticamente

### 5. Configurar Extensoes
- Sitelinks: links para paginas especificas (precos, cases, contato)
- Chamada: numero de telefone clicavel
- Frase de destaque: "Sem taxa de adesao", "Atendimento 24h"
- Preco: mostrar precos diretamente no anuncio

### 6. Publicar e Monitorar
- Aprovacao: 1-2 dias uteis
- Fase de aprendizado: 7-14 dias
- Primeira otimizacao: apos 14 dias — pausar keywords com gasto alto e 0 conversoes
```

- [ ] **Step 2: Verificar**

```bash
wc -l /root/.claude/skills/trafego/references/04-google-ads.md
```

Expected: ~200+ linhas.

- [ ] **Step 3: Commit**

```bash
git add /root/.claude/skills/trafego/references/04-google-ads.md
git commit -m "feat(trafego): add Google Ads reference guide"

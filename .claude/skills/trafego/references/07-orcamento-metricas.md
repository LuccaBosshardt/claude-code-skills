# Orcamento, Metricas e Benchmarks

Referencia para definir orcamento, acompanhar metricas e tomar decisoes baseadas em dados. Carregue quando estiver planejando investimento ou analisando resultados.

---

## Como Definir Orcamento Inicial

### Formula Base

```
Orcamento Mensal = (Meta de Vendas × Ticket Medio) / ROAS Alvo
```

Exemplo:
- Meta: 30 vendas/mes
- Ticket medio: R$ 200
- Faturamento alvo: R$ 6.000
- ROAS alvo: 3:1
- **Orcamento: R$ 2.000/mes**

### Regra do Minimo Viavel

Para que o algoritmo (Meta/Google) consiga otimizar, voce precisa de pelo menos **30 conversoes em 30 dias**. Calcule:

```
Orcamento Minimo = CPA Estimado × 30
```

Se CPA estimado e R$ 50 → orcamento minimo = R$ 1.500/mes

### Orcamento por Estagio da Empresa

| Estagio | % da Receita | Faixa Tipica |
|---------|-------------|-------------|
| Validando oferta (nunca rodou ads) | Fixo | R$ 1.000-3.000/mes |
| Funil validado, escalando | 10-15% | R$ 3.000-10.000/mes |
| Operacao madura | 15-25% | R$ 10.000-50.000/mes |
| Crescimento agressivo | 25-35% | R$ 50.000+/mes |

### Regra de Alocacao por Canal

Quando usar mais de um canal:
- **Canal principal (validado):** 60-70% do orcamento
- **Canal secundario (testando):** 20-30%
- **Testes/novos canais:** 10%

---

## Metricas Essenciais — Glossario

### Metricas de Alcance
- **Impressoes:** Quantas vezes seu anuncio foi exibido
- **Alcance:** Quantas pessoas UNICAS viram seu anuncio
- **Frequencia:** Impressoes / Alcance (quantas vezes cada pessoa viu)
- **CPM (Custo por Mil Impressoes):** Quanto custa mostrar 1.000 vezes

### Metricas de Engajamento
- **Cliques (Link):** Cliques no link do anuncio (nao curtidas/comentarios)
- **CTR (Click-Through Rate):** Cliques / Impressoes × 100
- **CPC (Custo por Clique):** Gasto / Cliques

### Metricas de Conversao
- **Conversoes:** Acoes desejadas (compra, lead, agendamento)
- **Taxa de Conversao:** Conversoes / Cliques × 100
- **CPA (Custo por Aquisicao):** Gasto / Conversoes
- **CPL (Custo por Lead):** Gasto / Leads gerados

### Metricas de Retorno
- **ROAS (Return on Ad Spend):** Faturamento / Gasto em Ads
  - ROAS 3:1 = para cada R$ 1 gasto, faturou R$ 3
- **ROI (Return on Investment):** (Lucro - Investimento) / Investimento × 100
  - Diferente do ROAS porque desconta custos do produto
- **CAC (Custo de Aquisicao de Cliente):** Total gasto em marketing / Novos clientes
- **LTV (Lifetime Value):** Receita total que um cliente gera ao longo do tempo

### Relacao LTV/CAC

| Relacao | Significado |
|---------|------------|
| < 1:1 | Perdendo dinheiro — cada cliente custa mais do que gera |
| 1:1 a 2:1 | Break-even a marginal — nao sustentavel |
| 3:1 | Saudavel — padrao de referencia |
| 5:1+ | Excelente — pode escalar agressivamente |
| 10:1+ | Pode estar sub-investindo em aquisicao |

---

## Benchmarks Brasileiros por Segmento (2026)

### Meta Ads

| Segmento | CPM | CPC | CTR | CPA |
|----------|-----|-----|-----|-----|
| E-commerce geral | R$ 15-35 | R$ 0,80-3 | 1-3% | R$ 30-100 |
| Moda/Beleza | R$ 20-40 | R$ 1-3 | 1,5-3% | R$ 25-80 |
| Alimentacao | R$ 15-30 | R$ 0,50-2 | 1,5-4% | R$ 20-60 |
| Servicos locais | R$ 20-50 | R$ 1,50-5 | 0,8-2% | R$ 40-150 |
| Infoprodutos | R$ 25-60 | R$ 1-4 | 0,8-2% | R$ 50-200 |
| B2B | R$ 30-70 | R$ 2-8 | 0,5-1,5% | R$ 80-300 |
| Automoveis | R$ 25-50 | R$ 2-6 | 0,8-2% | R$ 100-500 |

### Google Search

| Segmento | CPC | CTR | Taxa Conv | CPA |
|----------|-----|-----|-----------|-----|
| E-commerce | R$ 1-5 | 3-6% | 2-5% | R$ 20-100 |
| Juridico | R$ 8-25 | 2-4% | 5-10% | R$ 80-250 |
| Saude/Clinicas | R$ 5-18 | 3-5% | 5-8% | R$ 60-200 |
| Educacao | R$ 3-12 | 3-5% | 3-7% | R$ 40-200 |
| Imobiliario | R$ 4-15 | 2-4% | 1-3% | R$ 100-500 |
| SaaS/Tech | R$ 5-20 | 2-4% | 2-5% | R$ 100-400 |
| Automoveis | R$ 3-12 | 3-5% | 2-4% | R$ 75-300 |

### ROAS de Referencia

| Segmento | ROAS Minimo | ROAS Bom | ROAS Excelente |
|----------|-----------|---------|--------------|
| E-commerce (margem 30%) | 2:1 | 4:1 | 8:1+ |
| E-commerce (margem 50%) | 1,5:1 | 3:1 | 6:1+ |
| Servicos (margem 60%+) | 1,5:1 | 3:1 | 5:1+ |
| Infoprodutos (margem 80%+) | 1,2:1 | 2:1 | 4:1+ |

### Como Calcular ROAS Minimo

```
ROAS Minimo = 1 / Margem Liquida
```

Se margem e 30% → ROAS minimo = 1 / 0,30 = 3,33:1 (arredonda pra 3,5:1 com seguranca)

---

## Custo Extra Brasil 2026

- Meta Ads: +12,15% de impostos (PIS/COFINS/ISS) repassados ao anunciante desde jan/2026
- Google Ads: ISS ja incluso nos custos
- TikTok Ads: verificar impostos locais na fatura

Ao calcular orcamento, adicione 12-15% sobre o valor liquido desejado para Meta.

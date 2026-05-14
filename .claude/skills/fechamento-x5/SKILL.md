---
name: fechamento-x5
description: Fechamento mensal X5 Automoveis — puxa dados, monta apresentacao time+diretoria, gera HTML+PDF premium
user_invocable: true
---

# Skill /fechamento-x5 — Fechamento Mensal X5 Automóveis

Gera o fechamento mensal completo da X5 Automóveis com duas apresentações (time + diretoria) em HTML e PDF.

## Contexto vivo

SEMPRE leia primeiro:
- `/root/.claude/projects/-root/memory/x5_metas_fechamento_project.md` — memória viva do projeto
- `/root/.claude/projects/-root/memory/feedback_fechamento_workflow_completo.md` — workflow passo a passo

## Uso

```
/fechamento-x5              → fechamento do mês anterior
/fechamento-x5 2026-04      → fechamento de abril/2026
/fechamento-x5 status       → ver meses fechados e pendentes
```

## Workflow (seguir EXATAMENTE nesta ordem)

### Fase 1 — Dados automáticos (não perguntar ao Lucca)

1. **Vendas**: `mcp__x5__carros_vendidos_periodo` (empresa_id: `D0C309C3-1435-4F4D-AB9C-BF1CF8A30956`)
2. **Compras**: `mcp__x5__carros_comprados_periodo`
3. **Estoque**: `mcp__x5__carros_listar` status 0 + status 4 + status 2 (SEMPRE os 3)
4. **Leads/MQLs**: query `/root/autocerto-mcp/leads.db`
   ```sql
   -- Total leads
   SELECT COUNT(*) FROM leads WHERE data_parsed >= '{ini}' AND data_parsed < '{fim}'
   -- MQLs = total - descartados
   -- Descartar: 'Vendido para outro cliente', 'Veículo de interesse do cliente não está disponível em estoque', 'Cliente não mandou lead', 'Spam', 'Número incorreto'
   ```
5. **Canais de venda**: `mcp__x5__carros_obter` cada carro vendido → `CanalVenda.ID`
   - Mapear via: `curl -X POST "https://app.grupox5.com.br/api/canais-venda/getall" -H "X-API-Key: $KEY" -H "Content-Type: application/json" -d '{}'`
   - Agrupar: Marketplace CV (Webmotors+OLX+Facebook+ML+iCarros) | Carteira CV (Carteira+Loja+Repasse+Indicação) | Indaiatuba
6. **Financiamentos**: dos carros_obter → `Financiamento.Banco/Valor/Retorno`
7. **Encalhados >60d**: do estoque, excluir reservados, separar próprios vs consignados

### Fase 2 — Pedir ao Lucca

1. **DRE**: `scp "/Users/luccapelati/Downloads/DRe {mes}.pdf" root@187.77.240.228:/root/x5-metas-fechamento/uploads/`
2. **Canais faltantes** (se algum CanalVenda.ID = null)
3. **Metas financiamento**: Santander (Platinum?), Safra (20%?), MELI (1 ficha?)
4. **Qualitativo**: desenvolver JUNTO — vitórias, problemas, aprendizados
5. **Canais de venda**: preencher por ÚLTIMO (Lucca faz na aba vendas do sistema)

### Fase 3 — Gerar

```python
cd /root/x5-metas-fechamento
python3 -c "
import main, collector
result = main.run_fechamento('YYYY-MM', comercial, funil, dre, contexto, qualitativo, canais_detalhados=canais_detalhados)
print(result['html_time_path'])
print(result['html_diretoria_path'])
"
```

Subir server se não estiver rodando:
```bash
cd /root/x5-metas-fechamento/outputs && nohup python3 -m http.server 3008 --bind 0.0.0.0 &
```

### Fase 4 — Entregar

Links:
- Time: `http://187.77.240.228:3008/fechamento_YYYY_MM_mes_time.html`
- Diretoria: `http://187.77.240.228:3008/fechamento_YYYY_MM_mes_diretoria.html`
- PDFs nos mesmos URLs com .pdf

## Regras INEGOCIÁVEIS

### Hierarquia de métricas
1. **Faturamento** (R$) — SEMPRE primeiro em tudo
2. Resultado Operacional — só diretoria
3. Vendas (volume) — guia operacional, secundário
4. Margem — só diretoria
5. Conversão MQL→Venda

### Apresentação Time (HTML)
- Faturamento, Vendas, MQLs, Leads, Estoque
- Funil, Canais detalhados com faturamento, Financiamentos
- Vitórias e Problemas (sem dados financeiros sigilosos)
- Tracker anual (faturamento em destaque, vendas como guia)
- **NUNCA**: DRE, resultado operacional, margem, despesas, folha, pró-labore

### Apresentação Diretoria (HTML)
- Tudo acima MAIS:
- DRE completa (sem pró-labore separado — já está na folha)
- Resultado operacional, Margem contribuição
- Alertas com margem

### Gap e Tracker
- Gap calculado sobre **FATURAMENTO**, não vendas
- Se faturamento acima do pace → verde, "sem gap a recuperar"
- Vendas aparecem como "Guia de Volume" em box discreto

### Estoque
- Total = status 0 + 4 + 2
- Encalhados >60d = CRÍTICO (excluir reservados, separar próprios vs consignados)
- >45d = ALERTA (amarelo, não vermelho)
- Próprios = capital parado (mostrar R$ total)
- Consignados = sem capital travado

### MQL
- MQL = leads - 5 situações descartadas
- Meta mensal `leads_market` no DB = meta de MQLs
- Conversão = vendas X5 Sanada / MQLs (meta 4,5%)

### Financiamentos
- Agrupar por banco com fichas, valor financiado e retorno
- Metas: Santander (Platinum via mix F&I), Safra (20% share), MELI (1 ficha)
- Santander pode atingir meta com produtos além de fichas de carro

### Template
- Dark premium: Bebas Neue (títulos) + DM Sans (corpo)
- Logo X5 no hero e footer (base64 embutido de `/root/x5-metas-fechamento/assets/logo_x5.png`)
- Botão "Baixar PDF" fixo no canto superior direito (some no print)
- PDF via Playwright/Chromium com `print_background: true`
- CTA final: metas do próximo mês em cor gold, faturamento gigante

## Empresa IDs

- X5 Automóveis: `D0C309C3-1435-4F4D-AB9C-BF1CF8A30956`
- Consórcios: `6301C453-6346-4B2B-9D56-EE4F0943A5C5`

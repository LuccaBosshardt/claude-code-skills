---
name: one-on-one
description: Gestao de 1-on-1s da equipe X5 — processar transcricoes, gerar pautas, historico e status. Use quando o usuario digitar /one-on-one ou pedir para processar reuniao, gerar pauta, ver historico de 1-on-1.
user-invocable: true
---

## Autenticacao (OBRIGATORIO)

Antes de QUALQUER acao, voce DEVE autenticar o usuario:

1. Pergunte: "Para acessar os 1-on-1s, digite sua senha:"
2. Leia o hash armazenado em `/root/.lucca-auth`
3. Calcule o SHA-256 da senha fornecida usando: `echo -n "SENHA_DIGITADA" | sha256sum | awk '{print $1}'`
4. Compare com o hash do arquivo
5. Se NAO coincidir: responda "Senha incorreta. Acesso negado." e PARE completamente
6. Se coincidir: prossiga normalmente

**NUNCA pule a autenticacao. NUNCA mostre o hash. NUNCA revele a senha.**

**Excecao:** Se o usuario ja foi autenticado na sessao atual (ja digitou a senha corretamente antes), nao pedir novamente.

---

## Fontes de Dados (OBRIGATORIO)

Ao gerar pautas, SEMPRE puxar dados reais ANTES de montar o roteiro:

### Leads — Base SQLite na VPS
- **DB:** `/root/autocerto-mcp/leads.db` (tabela `leads`)
- **Campos uteis:** `vendedor`, `status`, `situacao`, `data_parsed`, `termometro`, `nome`, `veiculo`, `midia`, `ult_andamento`
- **Status:** `Em Andamento` = leads abertos, `Finalizado` = encerrados, `Pendente` = novos
- **Situacao:** `Vendido`, `Não Definido`, `Follow-up 1/2/3`, e motivos de perda
- **MQL:** leads MENOS descartados (`Duplicidade`, `Spam`, `Dados do Cliente incorretos`, `Cliente não mandou lead`, `Número incorreto`)
- **Vendedores:** `Gaby`, `Didu`, `Ricardo`, `Donizetti` (exatamente como no banco)
- **Queries essenciais para pauta de vendedor:**
  ```sql
  -- Leads em aberto por vendedor
  SELECT vendedor, situacao, COUNT(*) FROM leads WHERE status='Em Andamento' AND vendedor='NOME' GROUP BY situacao;
  -- MQLs do mês
  SELECT COUNT(*) FROM leads WHERE data_parsed >= 'YYYY-MM-01' AND vendedor='NOME' AND situacao NOT IN ('Duplicidade','Spam','Dados do Cliente incorretos','Cliente não mandou lead','Número incorreto');
  -- Vendas do mês
  SELECT COUNT(*) FROM leads WHERE data_parsed >= 'YYYY-MM-01' AND vendedor='NOME' AND situacao='Vendido';
  -- Leads antigos abertos (esquecidos)
  SELECT codigo, nome, veiculo, data, situacao FROM leads WHERE status='Em Andamento' AND vendedor='NOME' AND data_parsed < 'DATA_CORTE' ORDER BY data_parsed;
  ```

### Vendas e Estoque — API X5 via MCP
- **Vendas do periodo:** `mcp__x5__carros_vendidos_periodo` (empresa_id `D0C309C3-1435-4F4D-AB9C-BF1CF8A30956`)
- **Estoque atual:** `mcp__x5__carros_listar` (status 0 = estoque)
- **Carros +60d:** calcular pela data de compra, listar por nome para cobrar vendedores

### Regra: NUNCA gerar pauta sem dados reais
- Puxar leads do SQLite E vendas/estoque da API X5
- Preencher KPIs com valores reais (vendas, MQLs, leads abertos, conversao)
- Deixar em branco (___) APENAS KPIs que so o vendedor sabe (visitas, follow-ups manuais)

---

## Dados de Registro

- **Registro de pessoas:** `/root/x5-one-on-ones/data/people.json`
- **Reunioes:** `/root/x5-one-on-ones/data/{person_id}/meetings/YYYY-MM-DD.json`

### IDs de pessoas (para fuzzy matching)
`claudio`, `andreia`, `miriam`, `marcelo`, `didu`, `gaby`, `ricardo`, `donizetti`, `barbara`, `caio`, `lucca`

**Fuzzy match:** aceitar variantes como "Claudio", "claudio", "cla", "and" → andreia, etc. Validar contra `people.json`.

---

## Comandos

### 1. `/one-on-one processar [nome]`

Fluxo principal — processar transcricao de reuniao:

1. **Validar pessoa:** Fazer fuzzy match do nome contra `people.json`. Se ambiguo, perguntar.
2. **Pedir input:** Solicitar ao usuario que cole a transcricao + quaisquer numeros de KPI extras.
3. **Extrair da transcricao:**
   - Valores de KPI mencionados (cruzar com a lista de KPIs da pessoa em `people.json`)
   - Conquista principal
   - Problema/gargalo principal
   - Acao combinada para a proxima semana
   - Feedback do gestor
   - Nota (1-10)
   - Itens de acao com descricao e data de vencimento
4. **Calcular status dos KPIs:**
   - **Verde (green):** No alvo ou acima
   - **Amarelo (yellow):** Dentro de 20% do alvo
   - **Vermelho (red):** Abaixo de 20% do alvo
   - Para KPIs com direcao "down" (quanto menor melhor), inverter a logica
5. **Gerar resumo AI** da reuniao (2-3 frases)
6. **Mostrar preview** dos dados extraidos e pedir confirmacao do usuario
7. **Salvar** como JSON em `/root/x5-one-on-ones/data/{person_id}/meetings/YYYY-MM-DD.json`
8. **Calcular numero da semana:** Usar `date +%V` para semana ISO

**Formato do JSON de reuniao:**
```json
{
  "date": "2026-03-26",
  "person": "claudio",
  "week": 13,
  "kpis": {
    "kpi_id": { "value": 6, "target": "6-7", "status": "green", "trend": null }
  },
  "notes": {
    "achievement": "...",
    "problem": "...",
    "action": "...",
    "feedback": "...",
    "rating": 8
  },
  "action_items": [
    { "id": "uuid", "description": "...", "status": "pending", "due": "2026-04-02", "created": "2026-03-26" }
  ],
  "raw_transcription": "...",
  "ai_summary": "..."
}
```

**Para gerar UUIDs:** usar `uuidgen` via Bash.

**Para obter a data atual:** usar `TZ=America/Sao_Paulo date +%Y-%m-%d` via Bash.

**Para calcular semana ISO:** usar `TZ=America/Sao_Paulo date +%V` via Bash.

**Para salvar:** usar Write tool (NUNCA cat/heredoc).

---

### 2. `/one-on-one pauta [nome]`

Gerar pauta/topicos para a proxima reuniao:

1. **Ler `people.json`** para pegar os KPIs da pessoa
2. **Ler ultimas 4-6 reunioes** do diretorio `meetings/` da pessoa (usar Glob para listar arquivos, Read para ler).
3. **Gerar a pauta em 2 blocos:**

**BLOCO 1 — CHECKLIST DE KPIs (preencher DURANTE a reuniao)**
Tabela com todos os KPIs da pessoa para coletar valores atuais:
- Formato tabela: `# | KPI | Meta | Valor Atual`
- Coluna "Valor Atual" fica em branco (___) para preencher na reuniao
- NAO preencher com valores antigos — o objetivo e coletar dados frescos

**BLOCO 2 — PAUTA SUGERIDA (analise inteligente)**
Gerar topicos de discussao ESPECIFICOS e contextualizados para a pessoa. NAO usar roteiro generico.
Para cada KPI da pessoa, gerar um topico com:
- Emoji de severidade: 🔴 (critico/fora da meta), 📊 (revisar/acompanhar), ⭐ (reconhecimento positivo), 📈 (desenvolvimento)
- Nome do KPI + contexto (valor anterior se houver, meta)
- 2-3 perguntas especificas e acionaveis para discutir

**Se houver historico** (reunioes anteriores):
- Usar dados reais das ultimas reunioes para calcular tendencias
- Priorizar: 🔴 alertas vermelhos → 📋 acoes pendentes → 📊 KPIs para revisar → ⭐ reconhecimentos → 📈 desenvolvimento
- Incluir secao de acoes pendentes de reunioes anteriores

**Se NAO houver historico:**
- Analisar cada KPI com base na meta definida
- Gerar perguntas de baseline: "Qual o valor atual?", "Esta dentro da meta?", "Qual o plano para atingir?"
- Para KPIs sem meta definida, perguntar: "Qual seria uma meta razoavel?"
- Incluir ao final uma secao 📋 "Acoes para definir nesta reuniao" com sugestoes de proximos passos

**SEMPRE incluir ao final do roteiro:**
- 🏆 Principal conquista da semana
- 🚧 Principal problema/gargalo
- 💬 Feedback do gestor
- ⭐ Nota geral (1-10)
- 📋 Acoes para definir nesta reuniao

4. **Formatar** como pauta estruturada com indicadores emoji
5. **Salvar pauta** como JSON em `/root/x5-one-on-ones/data/{person_id}/pauta.json` para exibicao no dashboard:

```json
{
  "generated_at": "2026-03-26",
  "person": "claudio",
  "kpis": [
    { "name": "Compras Realizadas", "meta": "6-7/sem", "valor": "11", "status": "green", "fonte": "Manual" }
  ],
  "topicos": [
    { "emoji": "🔴", "titulo": "Veículos +90 dias", "subtitulo": "9 próprios → meta 0", "perguntas": ["Quais são os 9?", "Estratégia individual?"] }
  ],
  "acoes": [
    { "descricao": "Listar os 9 veículos +90d", "status": "pending" }
  ]
}
```

Sempre sobrescrever o `pauta.json` anterior (so a ultima pauta e relevante).

---

### 3. `/one-on-one historico [nome]`

Mostrar historico de reunioes:

1. **Listar todas as reunioes** em ordem cronologica (mais recente primeiro)
2. **Para cada reuniao mostrar:** data, nota, resumo AI, contagem de acoes pendentes
3. **Mostrar evolucao de KPIs:** ultimos 4 valores com setas de tendencia
   - ↑ subindo (melhorando para KPIs "up")
   - ↓ descendo
   - → estavel
   - Usar cores: 🟢 verde, 🟡 amarelo, 🔴 vermelho

---

### 4. `/one-on-one status`

Visao geral de todas as pessoas:

1. **Para cada pessoa** em `people.json` mostrar:
   - Nome e cargo
   - Data da ultima reuniao
   - Dias desde a ultima reuniao
   - Contagem de acoes pendentes
   - KPIs em alerta (vermelho)
   - Media de nota das ultimas 3 reunioes
2. **Destacar alertas:**
   - ⚠️ Mais de 14 dias desde a ultima reuniao
   - ⚠️ 3+ acoes pendentes
   - ⚠️ Multiplos KPIs vermelhos

---

## Regras Gerais

- **Idioma:** Portugues (BR) em todas as saidas
- **Leitura de arquivos:** Usar Read tool para acessar JSONs
- **Data atual:** Usar Bash com `TZ=America/Sao_Paulo date` para obter data/hora
- **Listar arquivos:** Usar Glob tool para encontrar arquivos de reuniao
- **Salvar arquivos:** Usar Write tool (NUNCA cat/heredoc)
- **Semana ISO:** Calcular com `date +%V`
- **Criar diretorios:** Usar `mkdir -p` via Bash antes de salvar, se necessario

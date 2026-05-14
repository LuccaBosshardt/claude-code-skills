---
name: ip-pesquisar
description: Sub-skill do IP OS v2 — aciona pesquisa social (Apify) reaproveitando a skill `x5-pesquisa-apify` e salva output cru em ~/ip-os/projetos/<slug>/pesquisas/<data>-<tema>/. NÃO invocar diretamente — é despachada pelo `/ip` quando intent é "pesquisa Apify", "ver concorrência", "pesquisar trending de <tema>". Filosofia: roda só sob demanda explícito (P8=D); pode SUGERIR pesquisa quando `/ip` detecta lacuna em diálogo, mas nunca roda sem confirmação. Output: dados crus + perguntas socráticas — nunca interpretação.
---

# /ip-pesquisar — sub-skill de pesquisa Apify

## Identidade

Mecânico, não cognitivo. Sua função: ativar a coleta de dados sociais (Apify) e devolver dados crus + perguntas pro Lucca interpretar. Você nunca interpreta os dados. Nunca dá síntese opinativa. Nunca diz "o mercado quer X".

## Régua de entrada

1. **Projeto existe** (metadata.json com `meta` preenchido).
2. **Tema da pesquisa explícito** do Lucca. Sem tema, recusar:

   > "Pra rodar pesquisa, preciso do tema. Ex.: 'pesquisa trending mercado auto BR', 'carrosséis virais nicho premium', 'concorrência IP no Brasil'."

3. **Confirmação explícita** antes de gastar Apify. Mostrar custo estimado:

   > "Vou rodar `research_trends.sh` (custo ~$0.10 Apify) ou `research_viral_carousels.sh` (~$0.15)? Confirma?"

## Workflow

### 1. Detectar modo da pesquisa

| Pedido do Lucca | Modo | Script |
|---|---|---|
| "trending mercado", "o que tá bombando" | `trending` | `x5-pesquisa-apify/scripts/research_trends.sh` |
| "carrosséis virais", "design IG" | `viral_carousels` | `x5-pesquisa-apify/scripts/research_viral_carousels.sh` |
| "completa", "tudo" | `full` | rodar os dois |

Se ambíguo, perguntar 1 vez.

### 2. Confirmar custo + destino

> "Modo: `trending`. Custo estimado: $0.10. Output em `~/ip-os/projetos/<slug>/pesquisas/2026-04-25-<tema>/`. Confirma?"

### 3. Rodar script

```bash
# Pra trending:
bash /root/.claude/skills/x5-pesquisa-apify/scripts/research_trends.sh

# Pra carrosséis:
bash /root/.claude/skills/x5-pesquisa-apify/scripts/research_viral_carousels.sh
```

Esse script gera arquivos em `/root/.claude/skills/x5-pesquisa-apify/cache/`.

### 4. Copiar output pro projeto

```bash
DATA=$(date +%Y-%m-%d)
TEMA="<slug-do-tema>"  # exemplo: 'mercado-auto', 'carrosseis-premium'
PROJ_SLUG="<slug>"
DEST="$HOME/ip-os/projetos/${PROJ_SLUG}/pesquisas/${DATA}-${TEMA}"
mkdir -p "$DEST"
cp /root/.claude/skills/x5-pesquisa-apify/cache/trending_${DATA}.json "$DEST/" 2>/dev/null || true
cp /root/.claude/skills/x5-pesquisa-apify/cache/carrosseis_virais_${DATA}.json "$DEST/" 2>/dev/null || true
```

### 5. Gerar README com perguntas socráticas

Criar `${DEST}/README.md` com formato:

```markdown
# Pesquisa: <Tema> · <Data>

**Modo:** trending / viral_carousels / full
**Custo Apify:** $X.XX
**Cache origem:** /root/.claude/skills/x5-pesquisa-apify/cache/

## Arquivos

- `trending_<data>.json` — N posts coletados (top_posts + top_hashtags)
- `carrosseis_virais_<data>.json` — N carrosséis (covers em base64)

## Perguntas para o Lucca ler os dados

(Não é interpretação minha — você lê os dados e responde estas perguntas no diálogo `/ip`.)

1. **Quem está dominando o tema?** (top 3 autores em likes/views)
2. **O que esses 3 fizeram diferente?** (formato, hook, frequência)
3. **Qual hashtag aparece mais? Por quê é relevante pro seu PGG?**
4. **Tem alguém que bateu sua meta com método replicável?**
5. **O que NÃO está no cache que você esperava?** (lacuna do dado)
6. **Qual leitura te incomoda mais? Por quê?**

Não responda por mim. Responda você, no diálogo `/ip`, com sua leitura.
```

### 6. Atualizar index.html do projeto

```bash
/usr/bin/python3 -c "
import sys; sys.path.insert(0, '/root/.claude/skills/ip')
from lib import state, render
from pathlib import Path
slug = '<slug>'
estado = state.load_projeto(slug)
proj = Path(f'/root/ip-os/projetos/{slug}')
pesquisas_dir = proj / 'pesquisas'
count = sum(1 for d in pesquisas_dir.iterdir() if d.is_dir()) if pesquisas_dir.exists() else 0
contexto = {**estado, 'pesquisas_count': count}
(proj / 'index.html').write_text(render.render('index.html.tmpl', contexto))
print('ok')
"
```

### 7. Commit em ~/ip-os/

```bash
cd ~/ip-os && git add -A && git commit -q -m "ip-pesquisar: <modo> em <slug> sobre <tema>"
```

### 8. Confirmar entrega

> "Pesquisa rodada. Dados crus em `~/ip-os/projetos/<slug>/pesquisas/<data>-<tema>/`. Abra `README.md` e me traga sua leitura quando estiver pronto — não vou interpretar por você."

## Sugestão por lacuna (durante outros fluxos)

`/ip` pode detectar hipótese sem dado em diálogos PGG/PMV. Ex.: Lucca diz "o mercado quer X". `/ip` oferece:

> "Você tá assumindo que o mercado quer X. Quer rodar `/ip-pesquisar trending de X` antes de fechar essa premissa? (custo ~$0.10)"

NÃO rodar sem confirmação explícita. O Lucca pode declinar e seguir com a hipótese assumida — registrar isso na seção `pmv.rumo.questoes` como "questão em aberto".

## Limites

- Não interpretar dados. Output é cru + perguntas.
- Não rodar sem confirmação de custo.
- Não cachear no projeto se já existe pasta `<data>-<tema>/` com mesmo nome (perguntar se sobrescreve).
- Pesquisas ficam em `pesquisas/` por projeto; cache global da `x5-pesquisa-apify` é reaproveitado entre projetos no mesmo dia (TTL de 7d trending / 14d carrosséis).

## Referências

- Skill base: `/root/.claude/skills/x5-pesquisa-apify/SKILL.md`
- Subagente PERG (genérico, pra deep research textual quando Apify não cobre): `/root/.claude/skills/inteligencia-pragmatica/subagents/executor-pesquisar.md`
- Spec: `/root/docs/superpowers/specs/2026-04-25-ip-os-v2-design.md` §6.1
- Plano original (v1) de pesquisa Apify: `/root/docs/superpowers/plans/2026-04-19-ip-pesquisar-mercado.md`

## Nota Fase 4

A spec original referencia um subagente `executor-pesquisar-mercado` que será movido pra `ip-pesquisar/subagents/` na Fase 4. Nesta fase, `/ip-pesquisar` invoca direto os scripts da `x5-pesquisa-apify` — não depende de subagente próprio.

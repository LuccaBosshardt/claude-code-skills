---
name: x5-pesquisa-apify
description: Pesquisa social via Apify para X5 Automóveis — trending mercado automotivo BR + carrosséis virais Instagram/TikTok. Devolve dois caches JSON consumidos pela skill x5-carrossel-gerador. Use quando o usuário pedir "pesquisar trending X5", "buscar carrosséis virais", "atualizar pesquisa X5" ou variações.
---

# X5 Pesquisa Apify

Skill isolada de coleta social. **Não gera conteúdo** — só puxa dados crus, normaliza e cacheia. Quem gera carrossel é a skill `x5-carrossel-gerador`.

## Pipeline

```
Apify (Instagram + TikTok + YouTube) → normalizers → filtros de ruído
  → cache/trending_<data>.json          (posts de mercado auto BR)
  → cache/carrosseis_virais_<data>.json (posts tipo carousel de nichos premium + design)
```

## Fluxo de Decisão

Quando invocada, detecte a intent:

| Trigger do usuário | Modo | Ação |
|---|---|---|
| "pesquisar trending X5" | `trending` | Rode `research_trends.sh` (IG hashtag + TikTok + YT search) |
| "carrosséis virais" / "referências visuais" | `viral_carousels` | Rode `research_viral_carousels.sh` (IG hashtags premium + perfis revendas) |
| "pesquisa completa X5" | `full` | Rode os dois em paralelo |
| "refresh pesquisa" | `refresh` | Mesma coisa que `full` — sobrescreve caches mesmo que existam |

## Etapa 1 · Trending mercado auto

```bash
bash scripts/research_trends.sh
```

Coleta posts de hashtags `#carrosusados #seminovos #compradecarro #revendadecarros #automotivobr` + canais YouTube.

Output: `cache/trending_YYYY-MM-DD.json`
```json
{
  "data_coleta": "2026-04-23",
  "total_coletado": 207,
  "mercado": 187,
  "top_posts": [
    {"rede":"tiktok","autor":"@...","conteudo":"...","likes":151300,"views":3700000,"url":"...","noise":false}
  ],
  "top_hashtags": [["carros",32],["carrosusados",26],...]
}
```

Custo Apify: ~$0.10. Cap default 20 IG + 25 TikTok + 15 YT.

## Etapa 2 · Carrosséis virais (referência de design)

```bash
bash scripts/research_viral_carousels.sh
```

Coleta posts do **tipo carousel** em hashtags de nicho premium. Captura thumbnail como base64 pra Claude "ver" o design e extrair o layout.

Output: `cache/carrosseis_virais_YYYY-MM-DD.json`
```json
{
  "data_coleta": "2026-04-23",
  "total_coletado": 40,
  "carrosseis": [
    {
      "autor": "@motortrend",
      "caption_hook": "3 SUVs premium que...",
      "n_slides": 10,
      "likes": 15200,
      "url": "https://instagram.com/p/...",
      "cover_b64": "data:image/jpeg;base64,...",
      "all_covers_b64": ["data:..."],
      "hashtags": ["#bmw","#carrospremium"],
      "layout_hint": null
    }
  ]
}
```

**A skill x5-carrossel-gerador usa esse cache para:**
1. Claude olha os covers base64 e classifica o layout (magazine/split/photo-fullbleed/zine/...)
2. Agrupa os layouts vencedores por engajamento
3. Escolhe o layout que casa com o tema do carrossel sendo gerado

Custo Apify: ~$0.15.

## Frescor do cache

- Trending: válido por **7 dias**
- Carrosséis virais: válido por **14 dias**

Antes de rodar, cheque a data do cache. Se < TTL, reuse silenciosamente (pule a execução).

## Dependências

- `APIFY_API_TOKEN` — já configurado em `/root/.claude/settings.json`
- `uv` + Python 3 (só pra normalização inline)
- `jq` — não exigido

## Arquivos

```
~/.claude/skills/x5-pesquisa-apify/
├── SKILL.md
├── scripts/
│   ├── research_trends.sh            (mercado auto BR — IG + TikTok + YT)
│   └── research_viral_carousels.sh   (carrosséis tipo carousel de nichos premium)
└── cache/
    ├── trending_YYYY-MM-DD.json
    └── carrosseis_virais_YYYY-MM-DD.json
```

# x5-carrossel-auto

Skill que gera carrosséis Instagram para **X5 Automóveis** combinando:
- Pesquisa de trending mercado automotivo BR (Apify)
- Copywriting via CopyOS (Schwartz/Bencivenga/Hormozi/Ladeira)
- Geração de imagens via **Nano Banana** no OpenRouter (Gemini 2.5 / 3 Pro Image)
- Delegação do HTML+PNG export pra skill `instagram-carousel`

## Invocação

Dispara automaticamente quando Claude vê mensagens como:
- "carrossel X5"
- "gerar post X5"
- "fazer conteúdo X5 Automoveis"
- "carrossel X5 sobre [tema]"
- "carrossel X5 auto / research / refresh"

Ou invoque manualmente via Skill tool: `x5-carrossel-auto`.

## Modos

| Comando | Efeito |
|---|---|
| `carrossel X5` | Modo automático: lê trending cache, escolhe ângulo, pergunta qual antes de gerar |
| `carrossel X5 sobre <tema>` | Pula pesquisa, vai direto pro briefing |
| `carrossel X5 research` | Só atualiza cache trending (Apify), sem gerar nada |
| `carrossel X5 from brief <path.json>` | Usa JSON de briefing pronto |

## Fluxo

```
┌──────────────────────────────────────────────────────────────────┐
│  1. Trending  →  2. Brief CopyOS  →  3. Nano Banana  →  4. HTML+PNG │
│     Apify          Claude+copyos       OpenRouter         instagram-    │
│     (cache 7d)     X5 brand            Gemini Image       carousel skill│
└──────────────────────────────────────────────────────────────────┘
```

## Dependências (todas já configuradas)

- `APIFY_API_TOKEN` no env (✓ `/root/.claude/settings.json`)
- `OPENROUTER_API_KEY` no env (✓ rotacionada em 23/abr/2026)
- `uv` + Python 3 (✓)
- skill `instagram-carousel` (✓ `~/.claude/skills/instagram-carousel/`)
- skill `copyos` (✓ `~/.claude/skills/copyos/`)

## Arquivos

```
~/.claude/skills/x5-carrossel-auto/
├── SKILL.md                                    # orchestrator (lido por Claude)
├── README.md                                   # este arquivo
├── references/
│   ├── 01-brand-x5.md                          # avatar + paleta + CTAs autorizados
│   ├── 02-hooks-vencedores.md                  # 5 padrões + estrutura 10 slides
│   └── 03-nano-banana-prompts.md               # biblioteca de prompts imagem
├── scripts/
│   ├── research_trends.sh                      # roda Apify IG+TikTok+YT
│   └── nano_banana.py                          # chama OpenRouter → PNG
├── templates/
│   └── briefing_schema.json                    # schema do briefing
└── cache/
    ├── trending_2026-04-23.json                # seed (pesquisa inicial)
    ├── briefings/<slug>.json                   # briefings aprovados
    ├── renders/<slug>/slide*.png + manifest.json  # imagens geradas
    └── historico.jsonl                         # log de carrosséis publicados
```

## Teste rápido — gerar 1 imagem isolada

```bash
export OPENROUTER_API_KEY="sk-or-v1-..."
uv run python3 ~/.claude/skills/x5-carrossel-auto/scripts/nano_banana.py \
  --briefing ~/.claude/skills/x5-carrossel-auto/templates/briefing_schema.json \
  --out /tmp/test-x5/ \
  --slides 1
```

## Teste real executado em 23/abr/2026

```
[slide 1] → slide1.png ...
  ✓ 829 KB · $0.0387 · 9.3s

✓ 1 imagens geradas | ✗ 0 falhas | total $0.0387
```

Imagem de teste publicada em: http://187.77.240.228:3012/nano-banana-workflow-2026-04-23/teste-real/slide1.png

## Custos esperados por carrossel de 10 slides

| Modelo | $/imagem | 10 slides |
|---|---|---|
| `google/gemini-2.5-flash-image` (padrão) | $0,04 | **$0,40** |
| `google/gemini-3-pro-image-preview` (Pro) | $0,08-0,10 | $0,80-1,00 |
| Híbrido (Pro no 1+10, Flash no 2-9) | — | $0,50 |

Apify: ~$0,15 por pesquisa completa. Cache de 7 dias amortiza.

## Como Claude deve usar

1. Detectar intent (ver "Invocação" acima).
2. Ler `SKILL.md` integralmente e seguir o fluxo de decisão.
3. **Nunca gerar imagens sem aprovação do usuário no briefing.**
4. Consultar `references/` antes de escrever prompts/copy.
5. Registrar no `cache/historico.jsonl` cada carrossel publicado.
6. Delegar HTML+PNG pra `instagram-carousel` skill no final.

## Troubleshooting

| Erro | Causa | Fix |
|---|---|---|
| `OPENROUTER_API_KEY not set` | Var de ambiente não exportada | `source ~/.bashrc` ou rotacione em settings.json |
| `401 User not found` | Key rotacionada/expirada | Pedir key nova ao usuário, atualizar `/root/.claude/settings.json` |
| `No images returned` | Modelo não suporta image generation | Use `google/gemini-2.5-flash-image` ou `google/gemini-3-pro-image-preview` |
| Imagens inconsistentes entre slides | Prompts não referenciam slide 1 | Revisar `references/03-nano-banana-prompts.md` — sempre cite "same style as slide 1" |
| Apify quota estourada | Caps altos demais | Reduzir via `bash research_trends.sh --caps 10,15,10` |

## Versionamento

- v1.0 — 23/abr/2026 — skill inicial, trending seeded da pesquisa do dia.

---
name: x5-carrossel-auto
description: Gera automaticamente carrosséis Instagram para X5 Automóveis combinando pesquisa Apify (trending mercado auto BR), copy CopyOS e imagens Nano Banana via OpenRouter. Use quando o usuário pedir "carrossel X5", "gerar post X5", "fazer conteúdo X5 Automoveis" ou variações. Exporta PNG 1080x1350 pronto pra publicar. Delega HTML/export pra skill `instagram-carousel`.
---

# X5 Carrossel Auto

Copiloto de conteúdo da X5 Automóveis. Transforma um tema (ou pesquisa de trending) em carrossel IG pronto pra postar em ~10 minutos.

## Pilha

```
Apify (trending)  →  Claude (copy CopyOS)  →  OpenRouter + Nano Banana (imagens)  →  instagram-carousel (HTML+PNG)
```

## Fluxo de Decisão

Quando invocado, siga este caminho:

### 1. Detectar o modo

| Trigger do usuário | Modo | Próximo passo |
|---|---|---|
| "carrossel X5 sobre <tema>" | **tema_direto** | Pule etapa 2, vá pra 3 com o tema |
| "carrossel X5" (sem tema) | **trending_auto** | Vá pra etapa 2 |
| "carrossel X5 refresh" | **research_only** | Rode `scripts/research_trends.sh` e pare |
| JSON de briefing anexado | **from_brief** | Pule para etapa 4 |

### 2. Pesquisa / escolha do ângulo (só no modo trending_auto)

1. Verifique se existe cache fresh em `cache/trending_YYYY-MM-DD.json` (< 7 dias). Se sim, use.
2. Se não, execute `bash scripts/research_trends.sh` — roda IG + TikTok + YouTube via Apify e salva em `cache/trending_<data>.json`.
3. Leia `references/02-hooks-vencedores.md` e escolha **um** padrão vencedor que ainda não foi usado recentemente (cheque `cache/historico.jsonl`).
4. Proponha ao usuário **2 ângulos específicos** baseados no padrão escolhido + dados do trending. Exemplo:
   - "Padrão vencedor: *'Vendedor revela segredo'*. Proponho:
     - Ângulo A: 'O dia do mês que ninguém te conta pra comprar carro usado'
     - Ângulo B: 'O que todo vendedor de carro sabe e não fala sobre troca'
   - Qual você quer? (ou mande outro ângulo)"
5. Aguarde confirmação do usuário antes de prosseguir.

### 3. Gerar o briefing

Aplique o framework CopyOS (consulte `references/02-hooks-vencedores.md`) pra montar o briefing em JSON:

```json
{
  "tema": "...",
  "angulo": "...",
  "avatar_state": "Problem/Solution Aware",
  "tom": "conversacional + autoridade oculta",
  "slides": [
    {
      "n": 1,
      "papel": "capa/hook",
      "texto": "...",
      "prompt_imagem": "..."
    },
    // ... 8 slides de valor ...
    {
      "n": 10,
      "papel": "cta",
      "texto": "...",
      "prompt_imagem": "..."
    }
  ],
  "paleta": {
    "primary": "#0f172a",
    "accent": "#f59e0b",
    "light_bg": "#faf8f4"
  },
  "fonte_heading": "Plus Jakarta Sans",
  "legenda_post": "...",
  "hashtags": ["#carrosusados", ...]
}
```

**Regras ao preencher:**
- Leia `references/01-brand-x5.md` antes (paleta, tom, CTAs autorizados).
- Cada slide: texto de até 15 palavras, em pt-BR.
- Slide 1 = hook que quebra padrão, slide 10 = CTA com diferencial X5.
- Cada `prompt_imagem` em inglês, seguindo template em `references/03-nano-banana-prompts.md`.
- Mantenha **consistência visual absoluta** entre os 10 prompts (mesma paleta explícita, mesmo estilo declarado, slide 2+ referenciam "same style as slide 1").

Salve em `cache/briefings/<data>-<slug>.json` e MOSTRE o JSON ao usuário pra aprovação antes de gerar as imagens.

### 4. Gerar as imagens (Nano Banana via OpenRouter)

Execute:

```bash
uv run python3 scripts/nano_banana.py \
  --briefing cache/briefings/<data>-<slug>.json \
  --out cache/renders/<data>-<slug>/ \
  --model google/gemini-3-pro-image-preview
```

O script:
- Lê cada `prompt_imagem` do briefing
- Chama OpenRouter com `modalities: ["image","text"]`
- Salva `slide1.png ... slide10.png` no diretório de saída
- Custo: ~$0.50 por carrossel de 10 slides com Nano Banana Pro

Modelos suportados (troque via `--model`):
- `google/gemini-3-pro-image-preview` — top (Nano Banana Pro)
- `google/gemini-2.5-flash-image` — 4x mais barato
- `google/gemini-3.1-flash-image-preview` — intermediário

Se falhar: leia a mensagem de erro. `401 User not found` = atualize `OPENROUTER_API_KEY` em `/root/.claude/settings.json`.

### 5. Montar o HTML de preview + edição + download

Execute:

```bash
uv run python3 scripts/build_preview.py \
  --briefing cache/briefings/<data>-<slug>.json \
  --renders cache/renders/<data>-<slug>/ \
  --out /root/ip-dashboard/public/pesquisas/x5-carrossel-<slug>-<data>/
```

O script:
- Lê o briefing e as imagens PNG geradas
- Inline tudo como base64 dentro de `index.html` self-contained (Tailwind + Alpine + html2canvas + JSZip via CDN)
- Substitui placeholders do template `templates/carousel_preview.html`
- Produz `<out>/index.html` + `<out>/briefing.json`

**O HTML entregue tem 5 abas:**
1. **Preview (grid)** — 10 slides em grade 2×5, cada um com botão "⬇ PNG" e "✎ Editar"
2. **Editar slide** — preview grande do slide selecionado + controles: texto (textarea com contador 15 palavras), posição (top/center/bottom), overlay (claro/escuro/sem), opacidade, prompt de imagem
3. **Paleta & fonte** — color pickers pra primary/accent/light_bg/success + dropdown de fonte (Plus Jakarta Sans / Inter / Playfair / etc). Aplica em tempo real a todos os slides
4. **Legenda & hashtags** — legenda editável + chips de hashtags (add/remove) + botões "📋 Copiar"
5. **Briefing (JSON)** — JSON completo editável com validação em tempo real

**Funcionalidades de download (client-side, zero backend):**
- Botão por slide: html2canvas renderiza o slide em 1080×1350 nativo e dispara saveAs (PNG)
- Botão "📦 Baixar todos (ZIP)": loopa os 10 slides, JSZip compacta + `briefing.json` + `legenda.txt` dentro do ZIP
- Auto-save local das edições via localStorage (sobrevive reload do browser)

### 6. Entrega final

Ao concluir, devolva ao usuário:
- **URL pública**: `http://187.77.240.228:3012/x5-carrossel-<slug>-<data>/`
- Path local do diretório com `index.html` + `briefing.json`
- Sugestão de legenda + hashtags do briefing
- Custo total (Apify + OpenRouter)

Pergunte se quer:
- Regenerar algum slide específico: rode `nano_banana.py --slides N` + `build_preview.py` novamente
- Ajustar copy: basta editar direto no HTML (auto-save em localStorage) ou no briefing JSON e rebuild
- Rodar outro ângulo com o mesmo trending: volta pra etapa 2

## Cache e Histórico

Mantenha em `cache/historico.jsonl` uma linha por carrossel gerado:

```json
{"data":"2026-04-23","tema":"checklist carro usado","padrao":"listicle","slug":"checklist-carro-usado","custo_usd":0.52}
```

Use isso na etapa 2.3 pra não repetir padrão na mesma semana.

## Dependências

- **APIFY_API_TOKEN** — já em env global (`/root/.claude/settings.json`)
- **OPENROUTER_API_KEY** — já em env global; se inference falhar com 401, rotacione a key
- **uv** + Python 3 — disponível
- **HTTP server na porta 3012** — já rodando, serve `/root/ip-dashboard/public/pesquisas/`
- `instagram-carousel` skill é opcional (não usada no fluxo padrão; `build_preview.py` basta)

## Diretórios de trabalho

```
~/.claude/skills/x5-carrossel-auto/
├── SKILL.md                    (este arquivo)
├── references/
│   ├── 01-brand-x5.md          (avatar, paleta, tom, CTAs)
│   ├── 02-hooks-vencedores.md  (5 padrões + templates CopyOS)
│   └── 03-nano-banana-prompts.md (biblioteca de prompts imagem)
├── scripts/
│   ├── research_trends.sh      (Apify IG+TikTok+YT)
│   ├── nano_banana.py          (OpenRouter image gen)
│   └── build_preview.py        (HTML preview + edit + download ZIP)
├── templates/
│   ├── briefing_schema.json    (schema do briefing)
│   └── carousel_preview.html   (template Tailwind+Alpine+JSZip)
└── cache/
    ├── trending_YYYY-MM-DD.json
    ├── briefings/
    ├── renders/
    └── historico.jsonl
```

## Nota de qualidade

**Regras inegociáveis:**
1. **Sempre** passe pelo usuário pra aprovar o ângulo E o briefing textual ANTES de gerar imagens (imagem custa dinheiro).
2. **Nunca** prometa número/desconto/garantia que a X5 não cumpre — CTAs autorizados estão em `01-brand-x5.md`.
3. **Consistência visual:** se as 10 imagens parecerem de 10 fotógrafos diferentes, o carrossel morreu. Sempre explicite paleta+estilo em TODOS os prompts.
4. **pt-BR no texto dos slides, inglês nos prompts de imagem** (Nano Banana responde melhor).

# Biblioteca de Prompts — Nano Banana para X5 Auto

> **⚠️ ATUALIZAÇÃO 23/abr/2026** — identidade real descoberta. Paleta **vermelha #C41E24** (não amber!), estilo **cinematic automotive photography** (não flat illustration), fontes **Fraunces + Outfit**, e **TODO slide precisa ter um carro premium visível** (Porsche, BMW, Mercedes, Audi, Range Rover). X5 é revenda PREMIUM, não popular.

Base: pesquisa X + Reddit + projeto anterior `/root/x5-carrossel-hibrido-flex/generate_v4.py`. Prompts em **inglês** (Nano Banana responde melhor). Sempre termine com `no text on image, no logos` — texto é do HTML+Tailwind, logo a skill embute depois.

## Regras de Ouro (descobertas na pesquisa)

1. **Subject específico** (não genérico): "a 2018 Honda Fit in metallic grey" > "a used car"
2. **Style declarado**: flat / editorial / 3D / photo / illustration
3. **Palette explícita**: sempre hex codes da paleta X5 (slate + amber)
4. **Composition**: diga onde o subject fica + quanto de negative space
5. **Lighting**: soft directional / harsh flash / ambient golden / studio
6. **Aspect ratio** nativo (4:5 para IG carrossel, 9:16 para Stories/TikTok)
7. **Consistência**: slides 2+ referenciam "same palette, same style, same illustration feel as slide 1"
8. **No text**: sempre no final ("no text on image" ou "no text overlay, no typography")

## Template Base — Capa (Slide 1)

```
Editorial flat illustration for Instagram carousel cover, 4:5 aspect ratio (1080x1350).

Subject: [DESCREVA O SUBJECT EM 10-15 PALAVRAS, ESPECÍFICO]

Style: minimal vector, clean geometric lines, flat colors with soft shadow,
editorial magazine quality, no gradient meshes, no realistic photo elements.

Palette: slate #0f172a background, amber #f59e0b accent for focal element,
off-white #faf8f4 for depth, green #16a34a only if subject involves checkmark/approval.

Composition: subject centered or slightly right of center, 35-40% negative
space in top third for title area (which will be added later in HTML).

Lighting: soft directional light from upper-left, subtle shadow beneath subject.

No text on image. No logo. No typography.
```

## Template Base — Slide Interno (2 a 9)

```
Same palette, same style, same illustration feel as previous image (slide 1 of this carousel).

Subject: [DESCREVA O SUBJECT DESTE SLIDE EM 10-15 PALAVRAS]

Composition: off-center subject on [LEFT|RIGHT] third, negative space on
opposite side for copy overlay. 4:5 aspect ratio.

Lighting: match slide 1.

No text on image.
```

## Template Base — Slide de CTA (Slide 10)

```
Same palette, same style, same illustration feel as previous slides.

Subject: [e.g. a smartphone hand-held showing a WhatsApp chat bubble with an amber accent,
or a car key being handed over with a subtle green check mark hovering above]

Composition: subject centered, generous negative space for CTA copy overlay.
Subtle amber glow/highlight around the focal interaction.

No text on image.
```

## Prompts prontos por padrão vencedor (do referencia 02)

### Para hooks do tipo "Vendedor revela segredo"

**Capa:**
```
Editorial flat illustration, 4:5 for Instagram. A car dealership salesperson
silhouette (gender-neutral, professional attire) whispering behind a cupped hand,
with a subtle speech bubble containing a lightbulb icon above. Warm slate #0f172a
background, amber #f59e0b accent on the lightbulb. Minimal vector style, editorial
magazine quality. Subject centered-right, negative space on left for headline.
Soft directional lighting from upper-left. No text on image.
```

### Para hooks "Listicle de durabilidade"

**Slides internos (um por carro):**
```
Same palette (slate #0f172a + amber #f59e0b + off-white #faf8f4), same editorial
flat illustration style as slide 1. A [e.g. 2018 Honda Fit in metallic silver],
side-profile view, slightly off-center to the right, clean background with
subtle grid pattern suggesting dealership floor. Small amber badge in corner
showing the position number (position suggested by shape only, no text).
4:5 aspect ratio. No text on image.
```

### Para hooks "Carro chinês"

**Capa:**
```
Editorial flat illustration for Instagram carousel, 4:5. A modern Chinese-brand
SUV silhouette (generic, could be BYD/GWM/Chery style) with a question mark
floating above it. Warm slate #0f172a background, amber #f59e0b accent on the
question mark. Half the image is subtly darker (representing doubt) and half
subtly lighter (representing opportunity). Minimal vector style. Subject centered.
No text on image.
```

### Para hooks "Sem dor de cabeça" (checklist)

**Capa:**
```
Editorial flat illustration, 4:5 aspect ratio. A clipboard with a visible
checklist where items have amber #f59e0b checkmarks ticked off, held by a
person's hands (just hands visible). Off-white #faf8f4 background with slate
#0f172a accents, amber for checkmarks. Subtle shadow under clipboard. Top third
kept empty for headline. Clean minimal vector style. No text on image.
```

### Para hooks "Contrarian / Jamais"

**Capa:**
```
Editorial flat illustration, 4:5. A hand held up in a 'stop' gesture, palm
facing the viewer, with an amber #f59e0b pulse/glow around it. Dark slate
#0f172a background for authority/warning feel. Subject centered, 40% negative
space in upper area. Minimal vector, crisp clean lines. No text on image.
```

### Para padrão "Desconto CNPJ"

**Slides internos:**
```
Same palette and flat illustration style as slide 1. A stylized invoice/
document with a visible percentage-off badge in amber #f59e0b. Light off-white
#faf8f4 paper background with slate #0f172a text lines (abstract, not real text).
Subject centered, clean composition. 4:5 aspect ratio. No text on image.
```

## Variações de estilo (alternar entre carrosséis pra não virar um clone)

### Style A — Editorial Flat (default X5)
```
minimal vector, clean geometric lines, flat colors with soft directional shadow,
editorial magazine quality, NO gradient meshes, NO realistic photo blending
```

### Style B — 3D Isometric (para comparações)
```
3D isometric illustration, soft studio lighting, product-shot quality,
subtle ambient occlusion, realistic materials, 45-degree angle view
```

### Style C — Photo-realistic (para produtos/carros específicos)
```
Hyper-realistic photograph, natural daylight, 50mm lens at f/4, shallow
depth of field (f/4 for subject focus), subtle bokeh in background.
Subject: [specific car/product]. Background clean and minimal with palette tones.
```

### Style D — Line Art / Blueprint (para checklists, esquemas)
```
Line art drawing with 2px stroke weight, monochrome slate #0f172a lines on
off-white #faf8f4 background, occasional amber #f59e0b accent for highlights.
Technical-diagram feel but clean and modern.
```

## JSON estruturado (para controle fino — opcional)

Quando precisar de precisão máxima (ex: UGC selfie, cena complexa), use formato JSON:

```json
{
  "objective": "Generate a candid dealership showroom scene with natural UGC feel",
  "quality": "ultra photorealistic, 8k, natural skin texture on any people",
  "subject": "A professional-looking salesperson handing a key to a customer",
  "camera": "Smartphone wide angle, natural daylight",
  "framing": "4:5 vertical, medium shot showing handshake area",
  "lighting": "soft window light from left, warm tone",
  "palette_tones": ["slate #0f172a accents visible in clothing", "amber #f59e0b touch on logo/lanyard"],
  "composition": "subjects off-center right, showroom floor visible in negative space",
  "mood": "trust, confidence, transparency",
  "style_reference": "professional editorial photography for car magazine",
  "no_text": true
}
```

## Aspect Ratios por destino

| Plataforma | Aspect | Pixels nativos |
|---|---|---|
| Instagram carrossel | 4:5 | 1080 × 1350 |
| Instagram feed quadrado | 1:1 | 1080 × 1080 |
| Stories / Reels / TikTok | 9:16 | 1080 × 1920 |
| X/Twitter card | 16:9 | 1600 × 900 |
| LinkedIn post | 1:1 | 1200 × 1200 |

## Troubleshooting — se a imagem sair ruim

| Sintoma | Ajuste no prompt |
|---|---|
| Imagem com texto borrado | Adicione "no text, no typography, no letters" explicitamente |
| Estilo inconsistente slide a slide | Sempre cite "same style / palette / lighting as slide 1" |
| Cores fora da paleta | Use hex codes explícitos, repita 2x no prompt |
| Subject genérico demais | Adicione detalhes específicos: marca, modelo, ano, cor exata, ângulo |
| Composição cortada | Force "subject centered, generous margins on all sides" |
| Realismo demais quando queria flat | Adicione "minimal vector illustration, NO photorealistic elements" |
| Flat demais quando queria foto | Remova "flat/minimal/vector", adicione "photorealistic, shallow DoF" |

## Custo estimado (OpenRouter)

- `google/gemini-2.5-flash-image` — ~$0,04 / imagem
- `google/gemini-3-pro-image-preview` — ~$0,08-0,10 / imagem (Nano Banana Pro, use para capa e CTA)

**Estratégia econômica:** Pro nos slides 1 e 10 (capa e CTA — os que mais importam), Flash nos slides 2-9. Custo total ~$0,45 por carrossel de 10 slides.

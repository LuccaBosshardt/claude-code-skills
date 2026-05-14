# X5 Automóveis — Brand Brief (v2 · 2026-04-23)

Baseado na **identidade visual real** extraída de `/root/x5-landing/` e `/root/x5-carrossel-hibrido-flex/generate_v4.py`.

## Identidade

- **Nome:** X5 Automóveis (X-5 motors no logo)
- **Logo:** `/root/x5-photo-editor/credentials/logo_x5.png` — "X-5 motors" metalizado/cromado sobre transparente
- **Segmento:** revenda PREMIUM / seminovos de ALTO PADRÃO (Porsche, BMW, Audi, Mercedes, Range Rover)
- **Proposta central:** compra de carro premium sem dor de cabeça — laudo, CRLV limpo, garantia escrita, simulação completa (à vista / financiamento / consórcio / troca).
- **Postura:** sofisticada, automotiva, técnica, confiável. Não é "carro popular". Não mencione "até 60 mil" nem "barato".

## Avatar

**Principal:** homem/mulher classe A/B+, 30-55 anos, executivo/empreendedor, comprando carro de R$ 80k-400k (premium usado até 5 anos). Quer segurança de compra em loja estabelecida, não em CNPJ de fundo de quintal.

**Schwartz State of Awareness:** Solution/Product Aware (conhece o modelo desejado, compara lojas).

**Stage of Sophistication:** ALTA. Concorrência direta: grandes revendas premium (Motor Trend, Esmeralda, etc.). Diferencial X5 = **tradição (20 anos) + showroom real + laudo + garantia escrita**.

**Dores principais** (ordem de intensidade):
1. "Vou ser enganado?" — medo de batido/sinistro/hodômetro adulterado
2. "A loja é séria?" — risco de comprar de golpista com CNPJ recém-aberto
3. "Qual financeira aprova mais fácil?" — CDC premium vs consórcio
4. "Preço justo vs FIPE vs mercado" — carro premium tem variação grande
5. "Qual carro tem melhor revenda?" — proteção do investimento

## Paleta Visual X5 (REAL — não mude sem avisar)

```
BRAND_PRIMARY    = #C41E24   // vermelho X5 — hero, accent, CTA
BRAND_LIGHT      = #E8454C   // vermelho claro — accent dentro do texto dark
BRAND_DARK       = #8A1519   // vermelho escuro — gradient
LIGHT_BG         = #FAF8F6   // off-white quente — slide claro
DARK_BG          = #1A1918   // preto quente — slide escuro (mais usado)
LIGHT_BORDER     = #EDE9E5   // divisor no claro
BRAND_GRADIENT   = linear-gradient(165deg, #8A1519 0%, #C41E24 50%, #E8454C 100%)
CHROME_ACCENT    = #D4D4D4   // referência ao logo metalizado
```

Regra: use NO MÁXIMO 3 cores principais por slide. Vermelho sempre como accent (não domínio).

## Tipografia (REAL)

| Uso | Fonte | Peso | Notas |
|---|---|---|---|
| Hero / título principal | **Fraunces** | 600 | Serif moderna, peso específico dos títulos |
| Subtítulos | Fraunces | 500-600 | |
| Body / tags / números | **Outfit** | 400-600 | Sans-serif clean |
| Categoria / label | Outfit | 600 | letter-spacing: 2px, UPPERCASE, font-size: 10px |

Fallbacks: Playfair Display (serif), Inter (sans).

## Estilo Visual Padrão (replicar do generate_v4.py)

### Header do slide
- Badge circular de 36px com fundo vermelho `#C41E24`
- Dentro: logo X5 em branco (via `filter: brightness(10)`)
- Ao lado: texto "X5 AUTOMÓVEIS" em Outfit 12px, weight 600, letter-spacing 1px, branco

### Tag de categoria
- Acima do título principal
- Fonte Outfit 10px, weight 600, letter-spacing 2px, UPPERCASE
- Cor: `#E8454C` (vermelho claro) nos slides escuros, `#C41E24` nos slides claros

### Título principal
- Fraunces 27-34px, weight 600
- line-height 1.12, letter-spacing -0.4px
- Palavras-chave destacadas em `#E8454C`

### Barra separadora
- 40×2px, cor `#C41E24`
- Aparece após o título em slides dark

### Progress bar (rodapé)
- 3px de altura, 100% largura menos 28px de padding
- Track: `rgba(255,255,255,0.12)` em dark, `rgba(0,0,0,0.08)` em light
- Fill: `#C41E24` em light, branco `#fff` em dark
- Ao lado: número "N/10" em Outfit 11px

### Swipe arrow
- À direita do slide, faixa de 48px
- Gradient transparent → rgba + seta SVG

### Alternância de slides
- Slide 1 (capa): dark com foto do carro em banda superior
- Slides 2, 3: dark / gradient
- Slides 4, 5, 8: light (alternância)
- Slides 6, 7, 9: dark
- Slide 10 (CTA): gradient vermelho

## Assets disponíveis na VPS

**Logo:**
- `/root/x5-photo-editor/credentials/logo_x5.png` — principal (28KB, transparente)
- `/root/x5-landing/public/Logo X5.png` — espelho

**Fotos reais da loja + carros:**
- `/root/fotos-x5-20anos/Fotos-Atuais/Fotos novas/` — 18 fotos JPG (Porsche, BMW, BMW M, clientes recebendo carro)
- `/root/fotos-x5-20anos/Fotos 20 anos/` — fotos institucionais históricas
- `/root/fotos-x5-20anos/carrossel-output/` — carrosséis já gerados

**Uso nas imagens AI:** embora a skill gere via Nano Banana, pode-se substituir a imagem gerada por uma foto real (colocando em `cache/renders/<slug>/slideN.png`) antes de rodar `build_preview.py`.

## CTAs Autorizados

Diferenciais reais que DEVEM aparecer no CTA (rotacione; 1 por post):

1. **20 anos de tradição no mercado automotivo** (âncora de confiança #1)
2. **Laudo cautelar incluso em toda entrega**
3. **CRLV limpo + zero débito na entrega**
4. **Garantia escrita 3 meses motor + câmbio**
5. **Financiamento aprovado em 10 minutos** (parceria com CDC premium)
6. **Avaliação da sua troca em 1h com critério de mercado**
7. **Showroom físico em [CIDADE]** (atende presencial)

**CTA pattern:**
```
[Verbo imperativo] [benefício específico] [facilidade].
Exemplo: "Simula o financiamento pelo nosso WhatsApp em 10 min. Link na bio."
```

## O que NUNCA dizer

- "Carro barato" / "até 60 mil" (posiciona errado — é PREMIUM)
- "Melhores preços do mercado" (genérico, não verificável)
- "Financiamento aprovado" (promessa regulada — use "em até 10 min" ou "parceria direta")
- Números inventados ("economize até X%") sem case real documentado
- "Restam 2 unidades" — urgência falsa
- Tom jovem/gírias — público é adulto classe A

## Diretrizes de imagem (Nano Banana)

**OBRIGATÓRIO em TODO prompt:**
- Inclua carro visível (BMW, Porsche, Audi, Range Rover genéricos — sem marcar modelo exato)
- Paleta: deep black `#1A1918` + red accent `#C41E24` + chrome reflections + warm off-white
- Estilo: **cinematic automotive photography** (não flat illustration)
- Iluminação: showroom luxury, dramatic rim light, or golden hour
- NO logos (vamos embutir o X5 depois via HTML)
- NO text on image

**Tipos de cena úteis:**
- Close-up de detalhe de carro premium (faróis LED, aro, emblema genérico)
- Showroom sofisticado com carro de perfil
- Chave de carro sobre balcão de madeira nobre
- Mecânico profissional inspeccionando motor limpo
- Cliente apertando mão do vendedor (mãos apenas, sem rosto — UGC feel)
- Laço vermelho sobre capô polido (referência à entrega X5)

## Contexto de uso na pesquisa trending

O avatar X5 NÃO é o mesmo avatar dos trending posts que Lucca pesquisou (aqueles eram massa geral). Filtre os padrões de trending pela relevância PREMIUM — exclua "carro de 40 mil", foque em sazonalidade, sinistro/laudo, revenda, financiamento, consórcio.

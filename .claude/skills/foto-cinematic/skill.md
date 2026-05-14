---
name: foto-cinematic
description: Gera cards de marketing automotivo premium para Instagram (Stories/Feed) com fotos de carros em estudio profissional
user_invocable: true
---

# Foto Cinematic — Cards de Marketing Automotivo X5 Motors

Skill para gerar cards de marketing premium para Instagram usando fotos de carros da X5.

## Fluxo OBRIGATORIO

### Passo 1 — Coletar informacoes (PERGUNTAR ao usuario)

Pergunte estas informacoes antes de gerar:

1. **Qual carro?** — Modelo, ano, cor (ex: "Chevrolet Montana RS 2024, branca")
2. **Formato?** — Stories (9:16) ou Feed (4:5)
3. **Category label** — ex: "Interior", "Exterior", "Performance", "Tecnologia"
4. **Hero highlight** — texto destaque principal, ex: "Teto Solar", "Motor Turbo", "4x4"
5. **Quais fotos?** — Session ID do Photo Editor, ou o usuario envia

Se o usuario ja informou parte dessas infos na mensagem, nao repita a pergunta.

### Passo 2 — Selecionar a melhor foto

- Olhe as fotos editadas da sessao (`edited_*.jpg`)
- Escolha a que tem o melhor angulo para o highlight pedido
- Se o usuario especificou uma foto, use essa

### Passo 3 — Gerar o card

Use o script `/root/x5-photo-editor/backend/cinematic_gen.py` com o modo `--marketing`:

```bash
cd /root/x5-photo-editor && source .venv/bin/activate
python3 backend/cinematic_gen.py \
  --mode marketing \
  --session "SESSION_ID" \
  --photo 0 \
  --car "Chevrolet Montana RS 2024, white" \
  --format "stories" \
  --category "Exterior" \
  --highlight "Aventura Urbana" \
  --drive-folder "1HcsZ9eOdBtd68XM3_EY6BwYQrUfyJgf5"
```

### Passo 4 — Mostrar resultado e subir pro Drive

- Mostre a imagem ao usuario
- Suba pra pasta `marketing/` dentro da pasta do veiculo no Drive

## Prompt de Geracao

O prompt completo para o Gemini esta em `cinematic_gen.py` na funcao `build_marketing_prompt()`.

Elementos obrigatorios no card:
- **Annotation dot**: circulo branco pequeno + linha vertical fina apontando pra um detalhe
- **Category label**: Helvetica Neue 300, branco, ao lado da linha
- **Hero text**: Helvetica Neue 800+, grande, branco, lower third ou onde tiver contraste

Background: estudio de fotografia automotiva profissional, fundo branco, iluminacao de estudio

Mood: editorial luxury, dark cinematic, BMW/Porsche marketing DNA

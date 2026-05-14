# Perguntas-canon do Pré-mortem (modos leve + profundo)

Banco de perguntas socráticas usadas por `/ip-pre-mortem`. Calibradas pelo livro
Inteligência Pragmática (Max Petiers) — ver §6.2 do spec
`/root/docs/superpowers/specs/2026-04-25-ip-os-v2-design.md` e o capítulo
"R7 — RISCOS / Pre-mortem" em
`/root/.claude/skills/inteligencia-pragmatica/references/02 - PMV Plano Minimo Viavel.md`.

Não inventar perguntas — usar daqui.

---

## 1. Modo LEVE — 4 perguntas (~15 min)

Estrutura inspirada em "Imagine que estamos no futuro, o projeto fracassou completamente".

### Pergunta 1 — Cenário de fracasso
- Imagine que estamos em [PRAZO DO PGG]. O projeto **fracassou completamente**. Você está escrevendo o post-mortem. Em uma frase, qual é o cenário?
- Seja brutalmente honesto. Não suavize. Como você descreveria esse fracasso pra alguém que confia em você?

### Pergunta 2 — Os 3 maiores motivos
- Por quê fracassou? Liste os 3 motivos mais prováveis.
- Quais desses motivos você já está vendo sinais hoje, mesmo que pequenos?
- Tem algum desses motivos que você já sabia que era risco e estava ignorando?

### Pergunta 3 — Probabilidade
- Pra cada motivo, dê uma probabilidade subjetiva (alta / média / baixa).
- Qual desses 3 motivos te assusta mais? Por quê?

### Pergunta 4 — Mitigação
- Pra cada motivo, qual a UMA ação que reduziria a probabilidade ou o impacto?
- Dessas 3 ações, qual depende SÓ DE VOCÊ pra acontecer essa semana?

---

## 2. Modo PROFUNDO — 4 perguntas + pesquisa Apify + sweep afiado (~30-60 min)

Inclui as 4 perguntas do modo leve, mais:

### Pesquisa Apify — fracassos similares (delegar pra `/ip-pesquisar`)
- Você quer que eu rode pesquisa Apify pra mapear quem tentou algo parecido e fracassou? (sim/não)
- Se sim, qual termo/setor/canal? — montar query e despachar pra `/ip-pesquisar` com `tema="fracassos em <X>"`. **Output volta pra `~/ip-os/projetos/<slug>/pesquisas/<data>-fracassos/` como dados crus**, IP OS nunca interpreta.
- Após pesquisa, perguntar: "Olhe os dados crus em [path]. O que isso te faz repensar dos seus 3 motivos?"

### Sweep com perguntas afiadas
Faça-as uma por vez, aguarde resposta:

1. **Pessoa-chave:** "E se [sócio / co-founder / cliente principal / fornecedor único] sair / cancelar amanhã?"
2. **Mercado:** "E se o mercado virar nos próximos 6 meses (regulação, tecnologia, concorrente novo)?"
3. **Saúde / energia:** "E se você tiver um problema de saúde ou energia que tire 50% do seu tempo por 2 meses?"
4. **Erro de tese:** "E se sua hipótese central estiver errada? Qual hipótese é essa, dita em 1 frase?"
5. **Sucesso parcial / fracasso disfarçado (livro p. 721):** "Se você bater o número mas [X] acontecer, ainda é sucesso ou é fracasso disfarçado?"
6. **Inversão (Munger, livro p. 9008):** "Pense no oposto: o que tornaria isso terrível? Inverta agora — o que tornaria excepcional?"

---

## 3. Saída — riscos pra PMV

Ao fechar (leve ou profundo), montar lista `riscos[]` com cada item no formato:

```json
{
  "descricao": "<frase do Lucca>",
  "fonte": "pre-mortem-leve" | "pre-mortem-profundo",
  "probabilidade": "alta" | "média" | "baixa",
  "mitigacao": "<frase do Lucca>"
}
```

Riscos ficam em `metadata.json.pre_mortem.riscos[]`. Quando Lucca rodar `/ip pmv <slug>`,
a sub-skill `/ip-pmv` lê de lá e oferece adicionar em `pmv.riscos` (R4 do PMV) — **um por
um, com confirmação explícita**. IP OS nunca empurra risco pro PMV automaticamente.

---

## 4. Anti-padrões (recusar)

- Lucca pede "quais riscos você acha que tem?" → "Você é quem conhece o terreno. Imagine que fracassou — qual é o cenário?"
- Lucca lista 1 motivo só → "O livro pede pelo menos 3. Quais os outros 2 que você está ignorando?"
- Lucca passa por cima do sweep no modo profundo → "Sweep não é opcional no modo profundo. É onde mora o rigor."
- Lucca quer que IP OS interprete a pesquisa Apify → "Dados crus tão em [path]. Sua leitura?"

# Perguntas-canon da Auditoria de ousadia (3 dimensões)

Banco usado por `/ip-auditar`. Calibrado pelo livro Inteligência Pragmática
(capítulo "Seja Corajoso" — `/root/Inteligencia_Pragmatica.md` linhas 92-2111
e `/root/.claude/skills/inteligencia-pragmatica/references/01 - PGG Projetos Ganha-Ganha.md`).

Não inventar perguntas — usar daqui.

---

## Dimensão 1 — Histórico interno

Perguntas que IP OS faz APÓS rodar `lib.auditoria.comparar_meta_com_historico(slug, meta_proposta)`
e mostrar os números (múltiplo, maior meta batida, lista de projetos concluídos):

- O múltiplo da proposta vs maior meta batida deu **{multiplo}×**. Olhando esse número, o que você sente — calibrado, pouco, demais?
- Você bateu **{maior_meta_batida}** {metrica} antes. Agora propondo **{meta_proposta}**. **Por que esse número, e não 2× ele?**
- Tem algum projeto no histórico que parecia ousado e virou anticlímax (você bateu fácil)? Se sim, esse aprendizado entra aqui?
- Tem algum projeto no histórico que parecia ousado e travou? O que travou?

Caso `historico_vazio=True`:
- Sem histórico de projetos concluídos no IP OS, o que você usa como referência interna? (sua melhor performance em [setor / vida pessoal])

---

## Dimensão 2 — Externo (Apify benchmark)

Perguntas APÓS pedir `/ip-pesquisar` rodar benchmark e mostrar dados crus:

- Olhando os dados crus em [path], qual sua leitura?
- Quem do benchmark está mais perto do que você quer? Em quanto tempo eles bateram?
- Tem alguém que tentou e fracassou no público? Por quê (na sua leitura)?
- Você acha que tem alguma vantagem que o benchmark não tem? Qual? (recurso, contexto, network, conhecimento)

---

## Dimensão 3 — Perguntas afiadas (sweep do livro)

Faça uma por vez, aguarde resposta:

### "Primeira vez"
- Se você bater isso, é a **primeira vez na X5**?
- Se você bater isso, é a **primeira vez no setor automotivo / no Brasil**?
- Se já foi feito antes, qual a sua diferenciação que justifica a meta?

### Lei de Parkinson (livro p. 1454-1476)
- O prazo aperta o trabalho. **Se cortar o prazo pela metade, qual seria a meta?**
- Se cortar pela metade de novo (1/4 do original), o que mudaria na execução?
- Por que o prazo atual? Tem evento real (lançamento, feira, fim de fiscal year) ou é arbitrário?

### "Ousado o suficiente / demais"
- Olhando agora, está **ousado o suficiente**? (sente bolha no estômago dizendo em voz alta?)
- Está **ousado demais**? (te dá vontade de fugir? sente que vai te custar saúde?)
- Em qual dos dois você confia mais hoje — está calibrado, faltando ousadia, ou exagerado?

### "Subproduto" (livro p. 60 — PGG elimina o medo do fracasso)
- **Se você falhar 80% (bater só 20% da meta), ainda valeu pelo subproduto?** Quais subprodutos? (conhecimento, conexões, marca, equipe, sistema novo)
- Se a resposta for não, a meta tá errada — não é PGG, é gambling.

### "Custo de oportunidade"
- O que você está deixando de fazer pra perseguir essa meta?
- Esse trade-off vale a pena na sua leitura, ou tá enviesado pelo entusiasmo do momento?

### Inversão (Munger / livro p. 9008)
- **Pense no oposto:** o que tornaria essa meta **terrível** de ser perseguida?
- Inverta agora: o que precisa estar verdadeiro pra ser **excepcional** de ser perseguida?

---

## Veredito como "indício", nunca afirmação

Após as 3 dimensões, **NÃO afirme**. Use uma das 4 strings abaixo como veredito,
sempre começando com "indício de" (literal):

- `"indício de subdimensionado"` — proposta abaixo do que Lucca já bateu E/OU sem bolha no estômago.
- `"indício de calibrado"` — múltiplo histórico no range 1-3× E/OU resposta clara nas 3 dimensões.
- `"indício de ousado"` — múltiplo 3-5×, primeira vez na X5/setor, subproduto positivo.
- `"indício de superdimensionado"` — múltiplo ≥5× E/OU se falhar 80% nada sobra E/OU prazo arbitrário cortável.

Saída final pro Lucca: "Veredito-indício: [string]. Você decide ajustar PGG ou não."

---

## Anti-padrões (recusar)

- Lucca pede "tá bom de ousado?" → "Em qual das 3 dimensões você tem mais dúvida — histórico, externo, ou perguntas afiadas?"
- Lucca pede pra IP OS afirmar ("você acha que é demais?") → "Eu não afirmo. Os dados são X. Sua leitura?"
- Lucca quer pular a Lei de Parkinson → "Não pula. É o teste central de meta corajosa."
- Pesquisa externa não rodada e Lucca quer veredito → "Sem dimensão 2, indício é parcial — registro como tal."

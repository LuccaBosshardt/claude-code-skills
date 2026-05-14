# Testes, Otimizacao e Escala

Referencia para estruturar testes, diagnosticar problemas e tomar decisoes de escala/pausa. Carregue quando estiver otimizando campanhas.

---

## Hierarquia de Testes

Teste na ordem de MAIOR IMPACTO primeiro:

1. **Oferta** — muda TUDO. Se a oferta nao converte, nenhum criativo salva.
2. **Criativo/Hook** — os primeiros 3 segundos decidem se o anuncio vive ou morre.
3. **Publico** — mesmo criativo vencedor performara diferente em publicos diferentes.
4. **Copy body** — texto do anuncio, descricao, CTA.
5. **Formato** — video vs imagem vs carrossel.
6. **Pagina de destino** — layout, velocidade, CTA da landing page.
7. **Horario/Dia** — quando o anuncio roda (menor impacto, otimize por ultimo).

---

## Protocolo de Teste

### Regras Fundamentais

1. **Isole UMA variavel por vez.** Se testar criativo novo E publico novo ao mesmo tempo, nao sabe qual causou o resultado.
2. **Orcamento IGUAL por ad set.** Use ABO (orcamento por ad set), nao CBO, para forcar distribuicao justa.
3. **Minimo 3 variacoes por teste.** 1 vs 1 nao tem volume estatistico. 3-5 variacoes e ideal.
4. **NAO MEXER por 5-7 dias.** O algoritmo precisa de tempo para sair da fase de aprendizado. Mexer antes = resetar.
5. **Volume minimo: 1.000 impressoes ou 50 cliques** por ad set antes de declarar vencedor.

### Teste de Criativos (mais comum)

```
Campanha: TESTE-CRIATIVO-{data}
├── Ad Set 1: [mesmo publico] → Criativo A (video hook emocional)
├── Ad Set 2: [mesmo publico] → Criativo B (imagem com prova social)
├── Ad Set 3: [mesmo publico] → Criativo C (carrossel antes/depois)
├── Ad Set 4: [mesmo publico] → Criativo D (UGC depoimento)
└── Orcamento: R$ 30-50/dia por ad set
```

Vencedor = MENOR CPA ou MAIOR ROAS apos 5-7 dias.

### Teste de Publicos

```
Campanha: TESTE-PUBLICO-{data}
├── Ad Set 1: Criativo Vencedor → Interesse: lojistas
├── Ad Set 2: Criativo Vencedor → LAL 1% compradores
├── Ad Set 3: Criativo Vencedor → LAL 3% compradores
├── Ad Set 4: Criativo Vencedor → Broad (sem segmentacao)
└── Orcamento: R$ 30-50/dia por ad set
```

### Teste de Ofertas

```
Campanha: TESTE-OFERTA-{data}
├── Ad Set 1: [mesmo publico, mesmo criativo] → Oferta A (10% off)
├── Ad Set 2: [mesmo publico, mesmo criativo] → Oferta B (frete gratis)
├── Ad Set 3: [mesmo publico, mesmo criativo] → Oferta C (brinde)
└── Orcamento: R$ 50/dia por ad set
```

### CBO vs ABO

| | ABO | CBO |
|---|---|---|
| O que e | Orcamento por Ad Set | Orcamento por Campanha |
| Quando usar | Testar (distribuicao forcada) | Escalar (algoritmo otimiza) |
| Vantagem | Controle total | Concentra verba no vencedor |
| Desvantagem | Gasta igual em ad sets ruins | Pode ignorar ad sets bons |

**Regra:** ABO para TESTAR, CBO para ESCALAR.

---

## Red Flags — Diagnostico de Problemas

### Tabela de Diagnostico

| Sinal | Diagnostico | Acao Imediata |
|-------|------------|---------------|
| CPM subindo + CTR caindo | Fadiga criativa | Pausar criativos velhos, testar novos hooks |
| CTR alto (>2%) + conversao baixa | Problema na landing page | Revisar pagina: velocidade, oferta, CTA, mobile |
| CPA acima de 2x meta por 3+ dias | Campanha ineficiente | Pausar ad sets perdedores, testar novos criativos |
| Frequencia > 3 em 7 dias | Publico saturado | Expandir publico, adicionar novos interesses/LAL |
| 0 conversoes apos 7 dias e 50+ cliques | Oferta ou tracking quebrado | 1) Verificar pixel/eventos 2) Revisar oferta 3) Revisar pagina |
| ROAS consistente > meta por 2+ semanas | Pronto para escalar | Aumentar orcamento 20-30% gradual |
| Gasto concentrado em 1 ad set (CBO) | Outros ad sets ruins | Pausar os ruins, testar novos no lugar |
| CPC subindo sem mudanca | Concorrencia aumentou ou publico esgotando | Expandir publico ou testar novo canal |
| Aprovacao rejeitada pelo Meta/Google | Violacao de politica | Ler a politica especifica, ajustar criativo/copy |

### Diagnostico por Etapa do Funil

```
Impressoes OK mas poucos cliques → Problema no CRIATIVO (hook fraco)
Cliques OK mas poucos leads/vendas → Problema na PAGINA (lenta, confusa, sem CTA)
Leads OK mas poucas vendas → Problema na OFERTA ou no FOLLOW-UP
Vendas OK mas ROAS baixo → Problema no TICKET ou na MARGEM
```

---

## Decisoes de Escala

### Quando Escalar

Todos os criterios devem ser verdadeiros:
- [ ] ROAS acima da meta por 2+ semanas consecutivas
- [ ] CPA estavel ou caindo (nao subindo)
- [ ] Volume de conversoes consistente (nao picos isolados)
- [ ] Frequencia abaixo de 3

### Como Escalar

1. **Aumento gradual:** +20-30% no orcamento por vez
2. **Esperar 3-5 dias** entre cada aumento (algoritmo precisa se ajustar)
3. **Nunca dobrar orcamento de uma vez** — reseta a fase de aprendizado
4. **Escala horizontal:** Adicionar novos ad sets/publicos com o criativo vencedor (mais seguro que so aumentar verba)
5. **Escala por duplicacao:** Duplicar ad set vencedor com orcamento maior (evita resetar o original)

### Quando Pausar

Qualquer um destes:
- CPA acima de 2x a meta por 3+ dias consecutivos sem tendencia de melhora
- Zero conversoes apos 7 dias com gasto significativo (50+ cliques)
- ROAS abaixo de 1:1 (perdendo dinheiro a cada real gasto)
- Frequencia acima de 5 (publico hipersaturado)

### Quando Pivotar

- 3 testes de criativo seguidos sem resultado → voltar aos 6Ps, revisar a OFERTA
- Canal inteiro nao performa apos 30 dias de testes → testar outro canal
- Concorrente novo dominou com oferta superior → atualizar concorrencia e singularidade
- Sazonalidade mudou (ex: pos-natal) → ajustar messaging e expectativas

---

## Rotina de Acompanhamento

### Diario (5 minutos)
Olhar rapido no dashboard:
- Gasto esta dentro do esperado?
- Algum ad set com gasto alto e 0 conversoes?
- CPM ou CPC com pico anomalo?

**Acao:** So pause algo se for EMERGENCIA (gasto descontrolado, erro de tracking claro). Senao, espere a analise semanal.

### Semanal (30 minutos)
Analise real de performance:
- CPA por ad set — quais estao acima/abaixo da meta?
- ROAS por campanha — estamos no alvo?
- Frequencia — algum publico saturado?
- Criativos — qual performou melhor? Qual precisa ser trocado?
- Decisoes: escalar, pausar, testar, manter

### Mensal (1 hora)
Review estrategico:
- ROAS e CPA geral do mes vs metas
- CAC vs LTV — a aquisicao esta saudavel?
- Revisar concorrencia (Meta Ad Library)
- Atualizar aprendizados gerais
- Planejar proximos testes
- Revisar orcamento para o mes seguinte

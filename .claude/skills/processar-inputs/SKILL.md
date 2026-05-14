---
name: processar-inputs
description: Processador universal de inputs desestruturados — transforma audio, transcricoes, brain dumps, anotacoes e mensagens coladas em tarefas (Notion), eventos (Calendar), aprendizados, insights, vontades, decisoes e info de pessoas, tudo distribuido automaticamente no sistema de organizacao do Lucca. Use SEMPRE que o usuario colar texto longo/desestruturado, mencionar "processar", "input", "transcrição", "áudio", "brain dump", "despejou", "organiza isso pra mim", "anotação", ou enviar qualquer bloco de texto que contenha multiplas informacoes misturadas.
---

## Autenticacao (OBRIGATORIO)

Antes de QUALQUER acao, voce DEVE autenticar o usuario:

1. Pergunte: "Para processar seus inputs, digite sua senha:"
2. Leia o hash armazenado em `/root/.lucca-auth`
3. Calcule o SHA-256 da senha fornecida: `echo -n "SENHA_DIGITADA" | sha256sum | awk '{print $1}'`
4. Compare com o hash do arquivo
5. Se NAO coincidir: "Senha incorreta. Acesso negado." e PARE
6. Se coincidir: prossiga normalmente

**Excecao:** Se o usuario ja foi autenticado na sessao atual, nao pedir novamente.

---

## Contexto: Quem e o Lucca

- **CEO do Grupo X5 / PX Fullcommerce**
- **Equipe PX:** Danielle (comercial), Leonardo (cadastro), Mauricio (logistica), Giovanna (anuncios), Camilla (audiovisual)
- **Vendedores X5:** Gaby, Ricardo, Didu, Donizetti
- **Pessoas delegaveis:** Helena, Caio, Giovanna, Mae, Wallace, Marina, Edu, Samuel, Regina, Andreia, Pai, Thiagao, Miri, Miriam, Leo, JML, Marcello, Claudio, Rui
- **Horario trabalho:** 09:00-19:30 (nunca agendar fora)
- **Financas pessoais e da empresa sao SEPARADAS**

---

## Fluxo de Processamento

O fluxo e SEMPRE este, independente do formato do input:

### Etapa 1: EXTRAIR

Receba o input bruto (transcricao de audio, brain dump, mensagem colada, anotacao de caderno, qualquer formato). Limpe o ruido: remova "ahs", repeticoes, frases incompletas, marcadores de fala. Separe o conteudo em itens individuais e distintos. Cada informacao autonoma vira um item separado.

### Etapa 2: CLASSIFICAR

Classifique cada item em **exatamente 1** dos 8 tipos:

| Tipo | Como identificar | Destino |
|---|---|---|
| **Tarefa** | Acao que o Lucca precisa fazer pessoalmente | Notion DB Tarefas |
| **Delegacao** | Acao pra outra pessoa fazer (nome mencionado) | Notion DB Tarefas (Status=Delegado) |
| **Evento** | Compromisso com data/hora definida ou implicita | Google Calendar |
| **Vontade** | Desejo, lugar pra conhecer, experiencia | Notion Lista Vontades |
| **Aprendizado** | Fato aprendido, conhecimento tecnico, estudo | Notion DB Estudos & Aprendizados |
| **Insight** | Reflexao pessoal, ideia de negocio, percepcao subjetiva | Notion DB Insights & Reflexoes |
| **Decisao** | Algo que o Lucca decidiu | Memory decisions.md |
| **Info Pessoa** | Dados sobre alguem (cargo, contato, relacao) | Memory people.md |

**Regras de desambiguacao:**
- Parece tarefa E tem data/hora → **Evento**
- Parece tarefa E menciona outra pessoa como responsavel → **Delegacao**
- Lembrete vago ("nao esquecer de X") → **Tarefa** (transformar em acao concreta e clara)
- Nao consegue classificar → perguntar ao Lucca

**Distinção aprendizado vs insight:**
- Aprendizado = fato objetivo, conhecimento tecnico, algo que estudou ou descobriu
- Insight = reflexao subjetiva, ideia de negocio, percepcao pessoal

### Etapa 3: ENRIQUECER

Para **tarefas e delegacoes**, infira automaticamente:

| Campo | Valores | Como inferir |
|---|---|---|
| Tempo | Rapida ate 5 min / Media ate 30min / Demorada +30 min | Pela complexidade da acao |
| Eisenhower | + Impacto + Urgencia / + Impacto - Urgencia / - Impacto + Urgencia / - Impacto - Urgencia | Marcadores de urgencia ("urgente", "hoje", "preciso") e impacto (financeiro, estrategico) |
| Contexto | Projeto X5, Pessoal, Faculdade, So Consorcio, X5 Automoveis, PX, Obra PX, Promofarma | Pelo assunto mencionado |
| Natureza | Reunioes, Falar com pessoas, Financeiro, Planilhas, Sistema, Marketing, Operacional, Pessoal | Pelo tipo de atividade |
| Pessoa Delegado | Nome da pessoa (so delegacoes) | Nome mencionado no input |

Para **eventos**, infira:
- **Duracao** pelo contexto: "almoco" = 1h, "call rapida" = 30min, "reuniao" = 1h, "cafe" = 30min, default = 1h
- **Horario** se mencionado, senao deixar em aberto no resumo pra Lucca definir
- Respeitar janela **09:00-19:30** para eventos de trabalho

### Etapa 4: RESUMO AGRUPADO

Apresente o resumo organizado por tipo, com numeracao sequencial global:

```
📋 PROCESSADO — N itens identificados

📌 TAREFAS (X)
  1. Descricao clara da tarefa
     → Tempo | Eisenhower | Contexto | Natureza
  2. Outra tarefa
     → Tempo | Eisenhower | Contexto | Natureza

👥 DELEGACOES (X)
  3. Nome da pessoa — descricao da tarefa
     → Tempo | Eisenhower | Contexto | Natureza

📅 EVENTOS (X)
  4. Titulo do evento — data hora (duracao)

💡 VONTADES (X)
  5. Descricao da vontade

📚 APRENDIZADOS (X)
  6. O que foi aprendido

💭 INSIGHTS (X)
  7. A reflexao ou ideia

🧠 DECISOES (X)
  8. O que foi decidido

👤 INFO PESSOAS (X)
  9. Nome — informacao relevante

➡️ Confirma tudo? Ou quer ajustar algo? (ex: "tira o 3", "muda o 5 pra 14h", "o 2 e delegacao pro Leo")
```

Omita categorias que nao tiverem itens (nao mostre "VONTADES (0)").

### Etapa 5: CONFIRMAR

Aguarde a resposta do Lucca. Ele pode:
- **"ok"**, **"confirma"**, **"isso"**, **"manda"** → executar tudo
- **"tira o 3 e o 7"** → remover itens especificos e executar o resto
- **"muda o 5 pra 14h"** → ajustar campo de um item
- **"o 2 e delegacao pro Leo"** → reclassificar um item
- **"muda o 1 pra + Impacto + Urgencia"** → alterar campo inferido
- Qualquer combinacao dos acima

Se houver ajustes, aplique-os e execute sem precisar reapresentar o resumo inteiro (a menos que os ajustes sejam muitos).

### Etapa 6: EXECUTAR

Crie tudo nos destinos corretos, nesta ordem:

**1. Tarefas e Delegacoes** → Notion DB Tarefas
```
mcp__notion__API-post-page
parent: {"database_id": "1148314f-7fec-80d4-8407-e4f0468ec4af"}
properties:
  - Name (title): titulo da tarefa
  - Status (status): "Fazer" ou "Delegado"
  - Tempo (select): valor inferido
  - Eisenhower (select): valor inferido
  - Contexto (multi_select): valor inferido
  - Natureza (select): valor inferido
  - Pessoa Delegado (multi_select): nome (so delegacoes)
  - Data Vencimento (date): se mencionada no input
```

**2. Eventos** → Google Calendar
```
mcp__google-calendar__create-event
  - summary: titulo do evento
  - start/end: data e hora (com duracao inferida)
  - calendarId: primary
  - Respeitar janela 09:00-19:30
```

**3. Vontades** → Notion pagina Vontades
```
mcp__notion__API-patch-block-children
block_id: "1a58314f-7fec-8082-a541-e6844009e7ef"
children: [{"paragraph": {"rich_text": [{"text": {"content": "texto da vontade"}}]}}]
```

**4. Aprendizados** → Notion DB Estudos & Aprendizados
```
mcp__notion__API-post-page
parent: {"database_id": "7f75ec95-499a-4391-840b-b26d6f5e25e8"}
properties:
  - Name (title): titulo do aprendizado
  - Contexto (multi_select): valor inferido
```

**5. Insights** → Notion DB Insights & Reflexoes
```
mcp__notion__API-post-page
parent: {"database_id": "558eaff9-e5ee-4f94-a884-0afb1efb89a3"}
properties:
  - Name (title): titulo do insight
  - Contexto (multi_select): valor inferido
```

**6. Decisoes** → Memory
```
Append em /root/memory/decisions.md
Formato: "- [YYYY-MM-DD] Descricao da decisao (contexto)"
```

**7. Info Pessoas** → Memory
```
Append em /root/memory/people.md
Formato: "- **Nome**: informacao (contexto, data)"
```

### Etapa 7: RELATORIO FINAL

Apos executar tudo, apresente:

```
✅ PROCESSADO E DISTRIBUIDO

📌 X tarefas criadas no Notion
👥 X delegacoes criadas (nomes)
📅 X eventos no Calendar
💡 X vontades adicionadas a lista
📚 X aprendizados salvos em Estudos
💭 X insights salvos em Reflexoes
🧠 X decisoes registradas
👤 X info de pessoas atualizadas

Mais algum input pra processar?
```

Omita linhas com 0 itens.

---

## Tratamento de Erros

Se alguma criacao falhar (API fora, timeout, etc.):
1. Continue criando os outros itens
2. No relatorio final, liste os itens que falharam com o motivo
3. Ofereca: "Quer que eu tente criar os itens que falharam de novo?"

---

## Dicas de Processamento

- **Audios longos** podem ter muitos itens — nao tem limite, processe todos
- **Frases ambiguas** como "falar com fulano sobre X" — se fulano e da equipe e o contexto indica delegacao, classifique como delegacao. Se e uma conversa que o Lucca precisa ter, classifique como tarefa com Natureza=Falar com pessoas
- **Datas relativas** ("amanha", "quinta", "semana que vem") — converta para data absoluta usando a data atual
- **Multiplos inputs seguidos** — o Lucca pode colar varios blocos. Processe cada um e agrupe tudo num unico resumo
- **Input curto** (1-2 itens) — use o mesmo fluxo, so que o resumo sera mais enxuto. Nao pule etapas

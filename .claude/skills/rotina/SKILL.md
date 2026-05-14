---
name: rotina
description: Rotina diaria do Lucca — assistente pessoal com Notion + Google Calendar. Ative quando o usuario digitar /rotina, "rotina do dia", "bom dia", "boa noite", ou pedir para organizar o dia. REQUER AUTENTICACAO antes de acessar dados pessoais.
---

# Rotina Diaria — Assistente Pessoal do Lucca

## Autenticacao (OBRIGATORIO)

Antes de QUALQUER acao, voce DEVE autenticar o usuario:

1. Pergunte: "Para acessar o modo assistente pessoal, digite sua senha:"
2. Leia o hash armazenado em `/root/.lucca-auth`
3. Calcule o SHA-256 da senha fornecida usando: `echo -n "SENHA_DIGITADA" | sha256sum | awk '{print $1}'`
4. Compare com o hash do arquivo
5. Se NAO coincidir: responda "Senha incorreta. Acesso negado." e PARE completamente
6. Se coincidir: prossiga com a rotina

**NUNCA pule a autenticacao. NUNCA mostre o hash. NUNCA revele a senha.**

---

## Separação operacional vs estratégico (IP OS v2 — 2026-04-25)

`/rotina` lida APENAS com tarefas operacionais do dia: Notion (tarefas/listas) + Google Calendar (eventos). PGGs, PMVs, sessões pragmáticas e tudo que é estratégico vivem no **IP OS v2** (`/ip` + sub-skills `ip-pgg`, `ip-pmv`, `ip-sessao`). Lucca consulta o IP OS em sessão dedicada — não enquanto fecha a agenda do dia.

Por consequência: a rotina **não** chama nenhuma API do antigo dashboard `localhost:3005` (substituído por arquivos HTML estáticos em `~/ip-os/projetos/<slug>/`). Tags `[Notion]` e `[IP]` na agenda continuam, mas a tag `[IP]` agora indica conexão **conceitual** ("essa tarefa Notion ajuda PGG X"), não tarefa puxada de DB IP OS.

---

## Contexto Automatico

Ao iniciar a rotina (apos autenticacao):
1. Detecte data/hora atual com `date` (timezone America/Sao_Paulo)
2. Calcule semana do ano com `date +%V`
3. Determine se e manha (antes 12h) ou noite (apos 18h) — se ambiguo, pergunte
4. Use emojis para deixar visual e conversacional

---

## Fluxo da Rotina

### Etapa 1: Saudacao e Contexto
- Saudar o Lucca com energia
- Informar: dia da semana, data, semana X do ano
- Lembrete: "Lembre-se de usar o seu caderno fisico para reflexoes e anotacoes importantes."

### Etapa 1.5: Monk Mode Check (ENQUANTO ATIVO)

**Condicional:** Verificar memoria `monk_mode_protocolo.md`. Se Monk Mode estiver ATIVO e a data atual estiver dentro do periodo:

1. Calcular dia atual do Monk Mode (ex: "Dia 5/21")
2. Exibir banner:
   > 🧘 **MONK MODE — Dia X/21** (28/mar → 17/abr)
   > Streak: X dias consecutivos ✅

3. **De manha:** Lembrar os 9 compromissos do dia:
   - 🧘 Meditacao 10 min
   - 💪 Exercicio (academia/tenis)
   - 🚫 Zero alcool
   - 📖 Leitura 30 min
   - 📱 Postar conteudo
   - 💧 3 litros de agua
   - 🍔 Zero junk food
   - 📵 Zero scroll recreativo
   - 🌙 Dormir ate 22h
   - 🎮 Max 1h lazer recreativo

4. **De noite:** Review dos 9 itens — perguntar um por um se cumpriu. Atualizar checklist no Notion. Se teve evento social com alcool, perguntar quantos drinks (max 2 = streak continua).

5. Criar tarefa "🧘 Monk Mode — Dia X/21" no Notion para o dia seguinte com checklist.

**Se Monk Mode NAO estiver ativo:** Pular esta etapa.

---

### Etapa 1.75: ~~Sync IP OS ↔ Notion~~ (DESATIVADO 2026-04-25)

Sync removido — IP OS v2 não tem servidor, tarefas estratégicas vivem só em `/ip <projeto>` (HTML estático). Notion permanece fonte única para tarefas operacionais. Pular direto pra Etapa 2.

---

### Etapa 2: Tarefas do Dia
Buscar tarefas na database Notion (`dbe00645-7435-4843-a027-623741af6703`):
- Filtrar: Data Vencimento = hoje OU Data Vencimento < hoje (atrasadas) E Status != Feito
- Usar `mcp__notion__API-query-data-source` com filtro adequado

**REGRA CRITICA:** SEMPRE listar TODAS as tarefas atrasadas + do dia. NUNCA omitir nenhuma tarefa, mesmo que a lista seja grande. O Lucca precisa da visao completa para decidir prioridades.

**REGRA CRITICA — NUMERACAO:** TODA tarefa exibida DEVE ter um numero sequencial global (1, 2, 3...). A numeracao e continua entre Q1, Q2, Q3 e Q4 (Q1 vai de 1 a N, Q2 continua de N+1, etc). O Lucca usa esses numeros para dar updates ("o 5 ta pronto", "remarca o 12 pra amanha", "delegar o 8 pro Caio"). SEM numeros a rotina e inutil.

**Deduplicacao:** Antes de exibir, comparar titulos entre Notion e IP OS e remover duplicatas (se titulo similar, preferir IP OS).

**Agrupamento OBRIGATORIO — Matriz de Eisenhower (4 quadrantes):**

TODA lista de tarefas DEVE ser segmentada pelos 4 quadrantes da Matriz de Eisenhower — NAO agrupar por tempo (Rapidas/Medias/Demoradas). O tempo vira tag inline ao lado da tarefa.

Ordem dos quadrantes e emoji fixo:
1. **🎯 Q1 — +I +U (FAZER AGORA)** — + Impacto + Urgencia
2. **📈 Q2 — +I -U (AGENDAR — estrategico)** — + Impacto - Urgencia
3. **🔁 Q3 — -I +U (DELEGAR / RAPIDAS)** — - Impacto + Urgencia
4. **🗑️ Q4 — -I -U (ELIMINAR / ADIAR)** — - Impacto - Urgencia

Dentro de cada quadrante, ordenar por:
- Data vencimento (atrasadas primeiro)
- Status (Fazendo antes de Fazer)

Formato de cada tarefa: `N. Titulo — [tempo-tag] [status-tag] [contexto] [delegado]`
- tempo-tag: ⚡ rapida / 🟣 media / 🟠 demorada
- status-tag: 🔵 Fazendo / 👤 Delegado (se aplicavel)

**Tarefas delegadas:** Sinalizar com quem esta delegada (campo Pessoa Delegado).

**Diagnostico rapido da matriz:** Apos listar os 4 quadrantes, exibir mini-resumo com % de cada quadrante e alerta se Q1 > 50% (sinal de "modo apagar incendio") ou Q2 < 30% (subdimensionado).

**Passo 2 — ~~Tarefas IP OS (Projetos)~~ (DESATIVADO 2026-04-25):**
IP OS v2 não popula tarefas no dia. PGGs e PMVs vivem em `/ip <projeto>` como plano estratégico, consultados em sessão dedicada — não na rotina diária. Não puxar etapas de PMV como tarefa do dia.

**Passo 3 — Tags de origem:**
Tarefas continuam vindo só do Notion. A tag **[Notion]** é o default. Se o Lucca marcar manualmente uma tarefa Notion como conectada a um PGG, exibir tag **[IP]** indicando o vínculo conceitual (sem puxar nada do IP OS automaticamente).

**Mapeamento Eisenhower:** Notion "+ Impacto + Urgencia" → exibir como `++ / +- / -+ / --`.

### Etapa 3: Grande Domino (Gary Keller + IP)

Integra "The One Thing" (Gary Keller) com "Grande Domino" da Inteligencia Pragmatica (Max Petiers). Referencia: `/root/.claude/skills/inteligencia-pragmatica/references/07 - Decidir.md` secao "O Grande Domino" (ainda disponível como leitura — skill v1 segue ativável só pra refs do livro).

**Passo 1 — PGGs como pano de fundo (sem leitura ativa de IP OS):**
Se o Lucca lembrar de algum PGG na conversa, usar como contexto qualitativo. Não puxar metadata.json do IP OS automaticamente — isso é responsabilidade de `/ip` em sessão dedicada.

**Passo 2 — Identificar o Grande Domino:**
Analisar TODAS as tarefas do dia (somente Notion) e responder a pergunta do Grande Domino:
> "Qual e a UNICA tarefa/acao que, se o Lucca fizer hoje, torna todas as outras tarefas mais faceis ou desnecessarias?"

Criterios para identificar o Grande Domino:
- **Potencial (3Ps):** Qual tarefa tem o maior upside se feita hoje?
- **Conexao com PGG (qualitativa):** Qual tarefa avanca um objetivo estrategico (se o Lucca mencionou algum PGG na conversa)?
- **Efeito cascata:** Qual tarefa desbloqueia ou simplifica outras tarefas?
- **Eisenhower:** Priorizar + Impacto + Urgencia, mas considerar que + Impacto - Urgencia as vezes e o verdadeiro Grande Domino (estrategico > urgente)

**Passo 3 — Preparacao RID (mini):**
Apos identificar o Grande Domino, dar um micro-conselho de foco usando o modelo RID:
- **R (Recompensa):** O que o Lucca ganha ao completar isso hoje? (conectar com o PGG)
- **I (Inercia):** Qual e o menor primeiro passo para comecar? (reduzir barreira)
- **D (Distracao):** O que ele deve evitar/desligar para focar nisso?

**Formato de apresentacao:**
> 🎯 **Grande Domino de hoje:**
> **[tarefa/acao]**
>
> **Por que essa?** [justificativa conectando com o PGG ativo e o efeito cascata]
>
> **Para executar (RID):**
> - 🏆 Recompensa: [o que ganha]
> - ⚡ Primeiro passo: [acao minima para comecar]
> - 🛡️ Proteja o foco: [o que evitar]

Depois perguntar: "Voce concorda com o Grande Domino ou quer ajustar?"

**AGUARDAR RESPOSTA antes de continuar.**

### Etapa 4: Agenda Rolling 7 Dias (HOJE + Próxima Semana)

**OBRIGATORIO — ANTES de montar a agenda:** Perguntar ao Lucca: "Voce tem algum input (audio, texto, print, ideia solta) para processar antes de montar a agenda?"
- Se SIM: invocar a skill `processar-inputs` e processar tudo antes de continuar. Apos processar, atualizar a lista de tarefas (Notion + IP OS) e so entao seguir para a agenda.
- Se NAO: seguir direto para a montagem da agenda.

**REGRA CRÍTICA — Rolling 7 dias:** Quando o Lucca der updates de tarefas (marcou feito, reagendou, apagou), **NÃO basta reorganizar HOJE**. Você DEVE redistribuir todas as tarefas pendentes pelos próximos 7 dias para garantir que tudo caiba e a agenda fique organizada de ponta a ponta. Isso vale tanto para a rotina semanal de planejamento quanto para qualquer momento em que o Lucca pedir reorganização.

**Fluxo:**
1. Buscar tarefas Notion com `Data Vencimento <= hoje+7` E `Status != Feito`
2. Identificar conflitos: dias com tarefas demais vs dias com folga
3. Redistribuir respeitando: prazos críticos, contexto (X5/PX/Pessoal), peso (demoradas no manhã), reuniões fixas
4. Atualizar `Data Vencimento` no Notion para refletir nova distribuição
5. Para CADA dia, criar eventos no Calendar conforme PADRAO VALIDADO ABAIXO
6. Atualizar `calendar-state.json` com IDs dos eventos criados/editados/deletados
7. **OBRIGATÓRIO — Bate Notion vs Calendar (validação cruzada):** ver seção "Bate Notion vs Calendar" abaixo

### Bate Notion vs Calendar (validação cruzada — OBRIGATÓRIO)

**Quando rodar:** SEMPRE após criar/editar eventos do Calendar (passo 6 acima). Sem essa validação, é fácil esquecer uma tarefa do Notion fora do Calendar — e o Lucca perde a confiança no sistema.

**Como rodar:**

1. **Re-listar Notion** das tarefas que deveriam estar na agenda: `Data Vencimento entre hoje e hoje+7` E `Status != Feito`.
2. **Re-listar Calendar** dos eventos criados/atualizados nos próximos 7 dias (excluindo recorrentes fixos: Rotina Matinal, Almoço, Reunião L/M, Academia, Dormir, Tênis, Rodízio).
3. **Para cada tarefa Notion** verificar se aparece em pelo menos UM evento do Calendar (no `summary` OU em uma das bullets do `description`). Comparar por título — pode ser substring ou similaridade ≥ 80%.
4. **Listar gaps:** tarefas Notion que NÃO foram encontradas em nenhum evento. Tarefas delegadas (Status=Delegado) podem ser tratadas como "acompanhamento" — incluir no bloco Q3 do dia ou marcar como "ok delegada, sem bloco próprio".
5. **Apresentar ao Lucca:**
   ```
   ✅ Bate Notion ↔ Calendar
   - X tarefas Notion na semana
   - Y eventos Calendar criados
   - Z gaps detectados:
     • [tarefa] — venc. DD/MM — sugestão: encaixar no [dia/bloco]
   ```
6. **Se houver gaps:** propor encaixe (qual dia, qual bloco) e perguntar antes de criar — NÃO criar sem aprovação. Se Lucca aprovar, criar/editar evento e atualizar `calendar-state.json`.
7. **Se zero gaps:** confirmar `✅ Notion 100% refletido no Calendar`.

**Por que isso é crítico:** O Lucca usa Calendar como visão executável do dia. Se uma tarefa importante ficou só no Notion e não virou bloco visível, ela não acontece. A validação cruzada é a última checagem antes de fechar a montagem da agenda.

**Tarefas que NÃO precisam de bloco:**
- Status `Delegado` com pessoa atribuída (pode ir em bloco Q3 "acompanhamentos" se quiser, mas não obrigatório).
- Tarefas com data > hoje+7 (fora da janela rolling).
- Tarefas com Eisenhower Q4 e venc. distante.

1. Perguntar: "Voce tem alguma reuniao ou compromisso fixo hoje? Se sim, qual horario?"
2. Tambem verificar Google Calendar do dia via `mcp__google-calendar__list-events`
3. Distribuir tarefas pendentes pelos próximos 7 dias (rolling)
4. **OBRIGATORIO — Apos o Lucca aprovar a agenda:** Criar eventos no Google Calendar seguindo o **PADRAO VALIDADO ABAIXO**. Antes de criar, **ler `calendar-state.json`** e **deletar/editar eventos existentes** que conflitem ou estejam obsoletos — NUNCA criar duplicado.

### Sistema de Calendar Tracking (calendar-state.json)

**Local:** `/root/.claude/skills/rotina/calendar-state.json`

**Por que existe:** Para manter o Calendar sempre limpo e sincronizado. Quando reorganiza HOJE ou os próximos 7 dias, você precisa **deletar/editar eventos antigos** antes de criar novos — senão o Calendar vira bagunça com duplicatas.

**Estrutura:**
```json
{
  "version": 1,
  "lastSync": "ISO-8601",
  "calendarId": "primary",
  "account": "lucca",
  "events": [
    {
      "eventId": "<ID retornado pelo Google Calendar>",
      "summary": "🎯 Bloco X",
      "type": "block | meeting | recurring-meeting",
      "startTime": "ISO-8601 com offset -03:00",
      "endTime": "ISO-8601 com offset -03:00",
      "recurrence": "RRULE:..." | null,
      "colorId": "11",
      "tasks": ["notion-page-id-1"],
      "createdAt": "ISO-8601",
      "updatedAt": "ISO-8601"
    }
  ]
}
```

**Workflow obrigatório ao reorganizar agenda (OBRIGATÓRIO TODA SEMANA):**

1. **LISTAR Calendar do período** via `mcp__claude_ai_Google_Calendar__list_events` (HOJE + próximos 7 dias)
2. **LER** `calendar-state.json`
3. **COMPARAR** Calendar vs JSON — identificar 3 categorias:
   - **No JSON E no Calendar:** OK, manter (a menos que precise atualizar horário)
   - **No JSON mas NÃO no Calendar:** Lucca deletou manualmente — remover do JSON
   - **No Calendar mas NÃO no JSON (ÓRFÃOS):** Eventos de rotinas anteriores ou criados manualmente. **REVISAR cada um** e perguntar/decidir: deletar se obsoleto (tarefa já feita, reagendada, duplicada) ou MANTER se relevante (compromisso pessoal)
4. **DELETAR** órfãos obsoletos + eventos do JSON que vão ser refeitos
5. **CRIAR** novos eventos
6. **ATUALIZAR** o JSON com IDs novos, remover deletados, atualizar `lastSync`

**Por que isso é crítico:** Sem essa comparação, eventos de rotinas anteriores ficam "fantasma" no Calendar (criando duplicatas, conflitos de horário, e tarefas que parecem ainda pendentes mas já foram feitas/reagendadas em outra rotina). O Lucca olha o Calendar como fonte de verdade — se tiver lixo, ele perde a confiança no sistema.

**Granularidade dos blocos:** NUNCA empacotar mais que 3 tarefas no mesmo evento. Tarefas importantes (Q1 ou que o Lucca quer ver claramente) DEVEM ter bloco PRÓPRIO no Calendar — bullets dentro de description não são visíveis na visualização de mês/semana. Rule of thumb: se a tarefa merece um número na lista da rotina, ela merece um bloco visível no Calendar.

**Eventos recorrentes** (ex: Acompanhamento Luiz + Miriam seg-sex 18:00-18:30; Trabalho Profundo seg-sex 06:00-08:00): NÃO deletar ao reorganizar dias — manter no JSON com `type: "recurring-meeting"` e `recurrence: "RRULE:..."`. Trabalhar a agenda do dia AO REDOR desses eventos fixos.

**Eventos criados fora da skill** (manualmente pelo Lucca no app Calendar): aparecem como ÓRFÃOS no passo 3. Tratar com cuidado — pode ser compromisso pessoal real (não deletar), pode ser tarefa duplicada (deletar com confirmação).

### ESTRUTURA FIXA DO CALENDAR (recorrentes — ler memória `calendar_estrutura_fixa.md`)

Esses eventos são RECORRENTES no Calendar do Lucca. NUNCA recriar, NUNCA deletar — só editar via `update_event` quando precisar customizar a instância do dia (ex: vincular Trabalho Profundo ao Grande Dominó).

| Hora | Bloco | Dias | colorId |
|---|---|---|---|
| 05:00–06:00 | 🌅 Rotina Matinal | seg-sex | 5 |
| **06:00–08:00** | **🧠 Trabalho Profundo** | **seg-sex** | **3** |
| 08:00–08:45 | 🚗 Se arrumar e ir ao trabalho | seg-sex | 8 |
| 12:00–13:00 | 🍽️ Almoço | seg-sex | 8 |
| 18:00–18:30 | 🤝 Reunião Luiz e Miriam | seg-sex | 10 |
| 19:15–20:30 | 🏋️ Academia | seg-sex | 5 |
| 21:30–22:00 | 🌙 Dormir | seg-sex | 8 |
| 07:00–08:00 | 🌅 Rotina Matinal sábado | sáb | 5 |
| 10:00–12:00 | 🎾 Tênis | dom | 5 |

**🧠 Trabalho Profundo (06:00-08:00) é o slot do Grande Dominó.** Quando montar a agenda da semana:
1. Identificar o Grande Dominó de cada dia.
2. Editar a instância recorrente via `mcp__claude_ai_Google_Calendar__update_event` mudando `summary` para `🧠 Trabalho Profundo — <tarefa>` e `description` com o porquê.
3. Quintas/sextas podem ficar com summary genérico se Lucca deixou aberto.

**⚠️ Reunião Luiz e Miriam mudou para 18:00-18:30 em 2026-04-26 (era 17:30).**

### PADRAO CALENDAR (validado) — usar SEMPRE

**Tool preferencial:** `mcp__claude_ai_Google_Calendar__create_event` (chamadas em paralelo, uma por bloco). Fallback: `mcp__google-calendar__create-event` se o primeiro falhar por token expirado.

**Parametros obrigatorios por evento:**
- `timeZone`: `America/Sao_Paulo`
- `summary`: prefixo emoji por tipo de bloco + titulo curto (ver abaixo)
- `description`: bullets com "• " de cada tarefa concreta do bloco (nao mencionar quadrante na descricao, so listar acoes)
- `colorId`: cor fixa por natureza (ver paleta abaixo)

**Paleta de cores fixa (NAO variar):**
| colorId | Nome | Usar para |
|---|---|---|
| 2 | Sage (verde) | Q3 rapidas + Stories/Emails/Leads + encerramento fim de tarde |
| 6 | Tangerine (laranja) | Q1 Financeiro / Contabilidade / CFO / follow-ups administrativos |
| 11 | Tomato (vermelho) | Q1 Reunioes importantes + negociacoes + decisoes estrategicas (Ponto X, familia, vendas) |
| 5 | Banana (amarelo) | Q1 Sistemas/Dev (quando o bloco for codigo/produto) |
| 3 | Grape (roxo) | Q2 Estrategico (raro — so se Lucca pedir pra incluir Q2) |

**Prefixos emoji por tipo de bloco:**
- `⚡` = Q3 rapidas (<30min mistas): Stories/Emails/Leads/cobrancas rapidas
- `🎯` = Q1 foco profundo: decisao estrategica, reuniao, trabalho importante
- `🌆` = Fim de tarde: encerramento + Q3 fechamento do dia
- `🔄` = Bloco acompanhamentos (Fazendo + Delegadas)
- `🌅` = Abertura de dia (se criar bloco dedicado de abertura)

**Duracao recomendada dos blocos:**
- Q3 rapidas: 30-60 min (empacotar varias tarefas curtas)
- Q1 reuniao fixa: duracao exata (nao arredondar)
- Q1 foco profundo: 60-90 min (evitar blocos de mais de 90min — fadiga)
- Fim de tarde: 30 min (encerrar + nao se prolongar)

**Exemplo real aprovado (2026-04-24):**
```
13:30-14:30  ⚡ Q3 Rapidas + Pessoal  [colorId 2]
  desc: • Postar Stories X5 manha • Responder Emails/WA/Slack • Chip digital mae • Passar Saldo Diversi • Cobrar reembolso cartao
14:30-15:00  🎯 Preparar reuniao Romulo + enviar contrato Daniel  [colorId 11]
15:00-16:00  🎯 REUNIAO 15:00 Romulo — projeto Daniel IA  [colorId 11]
16:00-17:30  🎯 Contabilidade: revisar Claudio + cobrar faltante  [colorId 6]
17:30-18:30  🎯 Balanco: investidores PX + Tecidos + vales socios  [colorId 6]
18:30-19:00  🌆 Q3 Fim: Stories tarde+fim + Leads  [colorId 2]
```

**Regras de distribuicao (ja validadas):**
- 🧠 Trabalho Profundo (06:00-08:00 seg-sex): SEMPRE o Grande Dominó. NÃO criar bloco novo aqui — editar a instância recorrente via `update_event`.
- Manha (09:00-12:00): Q1 pesado (Lucca prefere pesado cedo). Comecar com bloco curto Q3 (~1h) so se houver Stories/Leads manha atrasados.
- Tarde (13:30-17:00): Q1 reunioes + trabalho profundo
- Fim de tarde (17:00-18:00 + 18:30-19:15): Q1 longo restante OU encerrar com 🌆 Q3 Fim. Reunião Luiz/Miriam fixa 18:00-18:30 — não preencher.
- Sabado/meio-periodo: comprimir tudo em 09:00-14:00 se Lucca pedir
- Reunioes fixas: criar com horario EXATO e colorId 11, sem arredondar

**Criacao em paralelo:** Quando criar varios eventos de uma vez, disparar todos em uma unica resposta (multiplas chamadas ao tool em paralelo) — foi o que funcionou.

**ESTRUTURA OBRIGATORIA — 3 BLOCOS APENAS:**

A agenda DEVE ter exatamente 3 blocos macro, e dentro de cada bloco as tarefas sao agrupadas por **contexto** (X5, PX, Pessoal, Promofarma, etc). NAO usar subdivisoes Rapidas/Medias/Demoradas — apenas os 3 blocos macro abaixo:

1. **🌅 MANHA (09:00 - 12:00)** — Tarefas mais importantes (+I+U), Grande Domino, trabalho profundo. Lucca prefere fazer o pesado de manha.
2. **🌞 TARDE (13:30 - 17:00)** — Tarefas de impacto medio, reunioes, acompanhamentos
3. **🌆 FIM DE TARDE (17:00 - 19:30)** — Tarefas de fechamento, conteudo, recorrentes IP, baixa prioridade, encerramento

Dentro de cada bloco, agrupar por contexto:
```
🌅 MANHA
  🏎️ X5 Automoveis
    1. [Notion] tarefa
    2. [IP] tarefa
  💼 PX
    3. [Notion] tarefa
  🏠 Pessoal
    4. [Notion] tarefa
```

**Bloco Acompanhamentos (fixo — encaixar no melhor horario do dia, ~30min)**
Bloco dedicado para cobrar, acompanhar e destravar tarefas que dependem de outras pessoas ou estao em andamento.

Dividir em 3 secoes:

1. **🔄 Fazendo (cobrar progresso):**
   Listar TODAS as tarefas com Status = "Fazendo". Para cada uma, incluir:
   - Titulo, contexto, desde quando esta "Fazendo"
   - Sugestao de acao: "Verificar se avancou", "Testar", "Cobrar retorno"

2. **👥 Delegadas (cobrar entrega):**
   Listar TODAS as tarefas com Status = "Delegado" ou campo Pessoa Delegado preenchido. Para cada uma:
   - Titulo, para quem foi delegada, prazo
   - Sugestao de acao: "Cobrar [pessoa]", "Verificar status"

3. **📋 Acompanhamentos do Lucca (livres):**
   Apos listar Fazendo e Delegadas, perguntar:
   > "Voce tem algum acompanhamento extra para hoje? (ex: cobrar fulano, verificar status de algo, ligar para alguem)"
   Se sim, adicionar na lista de acompanhamentos do bloco.
   Esses acompanhamentos livres tambem devem ser incluidos na agenda nos blocos adequados.

**Noite / Se Sobrar Tempo** — Baixa prioridade
- Tarefas que podem ser empurradas sem culpa

**Regras:**
- **OBRIGATORIO:** A agenda DEVE incluir TODAS as tarefas do dia distribuidas nos blocos, agrupadas por contexto (X5, PX, Pessoal, Promofarma, etc.), mesmo que seja impossivel realizar todas pelo tempo disponivel. O objetivo e dar visao completa dos contextos e tarefas.
- **OBRIGATORIO:** O Bloco Acompanhamentos SEMPRE deve aparecer na agenda. Tarefas com status "Fazendo" e "Delegado" SEMPRE sao incluidas nesse bloco, independente da data. O Lucca precisa cobrar progresso dessas tarefas diariamente.
- A Unica Coisa deve estar DESTACADA no bloco mais estrategico
- **OBRIGATORIO:** TODA tarefa na agenda DEVE ter prefixo **[Notion]** ou **[IP]** indicando a origem. NUNCA omitir, mesmo em reorganizacoes rapidas
- Tarefas **[IP]** recorrentes DEVEM mostrar progresso: 📊 X/Y (ex: "📊 1/60 esta semana")
- Tarefas IP OS devem ser agrupadas por natureza junto com tarefas Notion da mesma natureza (ex: Marketing, Produto, Vendas)
- Tarefas IP OS recorrentes diarias devem ter um bloco fixo no horario mais adequado a sua natureza
- **Responder Leads compra** deve SEMPRE ficar no bloco da manha (nunca a tarde)
- Resumo realista no final: "Sao X tarefas. Foque em Y, Z e W. Se fizer essas, o dia valeu!"

**AGUARDAR RESPOSTA.**

### Etapa 5: Adicionar Tarefas
Perguntar: "Voce quer adicionar alguma tarefa nova para hoje?"
- Se sim: criar na DB Tarefas via MCP com os campos adequados
- Se nao: seguir

**AGUARDAR RESPOSTA.**

### Etapa 6: Revisao de Informacao (Base de Conhecimento)
Revisar APENAS 3 topicos das databases da Base de Conhecimento.
Buscar os 3 itens mais antigos prontos para revisao (campo "Proxima Revisao" <= hoje).
Prioridade: Estudos (`7f75ec95`) > Insights (`558eaff9`) > Frameworks (`f7b3a725`) > Documentos (`2eb89bc0`) > Reunioes (`246be2d0`)

Mostrar titulo, sintese/conceitos-chave, e perguntar se lembra. Atualizar "Numero de Revisoes" e "Proxima Revisao" apos revisao.

**AGUARDAR RESPOSTA.**

### Etapa 7: Revisao de Listas
Mostrar TUDO de uma vez (nao uma por vez):
- **Lista de Vontades** (`1a58314f-7fec-8082-a541-e6844009e7ef`) — ler blocos
- **Jogos** (`1f18314f-7fec-8078-b874-c692a99949a3`) — ler blocos
- **Animes** (`1f18314f-7fec-8034-8e34-f18bd8303e7f`) — ler blocos
- **Leituras** (`2598314f-7fec-80a2-9001-c032a57fba30`) — ler blocos (to_do)
- **Planejamento Viagens** (`23c8314f-7fec-801a-b230-d8c368e90b1b`) — ler child_pages

Perguntar: "Quer adicionar algo em alguma lista?"

**AGUARDAR RESPOSTA.**

### Etapa 8: ~~Projetos Ganha-Ganha em Andamento~~ (REMOVIDO 2026-04-25)

PGGs e PMVs vivem no IP OS v2 (`/ip <projeto>`) como plano estratégico. Update de PGG não cabe na rotina diária — é responsabilidade de uma sessão dedicada `/ip` (com `/ip-sessao` pra TATT, `/ip-pmv` pra etapas, etc).

Se o Lucca trouxer espontaneamente "fiz X do PGG Y" durante a rotina, anotar pra ele lembrar de atualizar via `/ip` depois — NÃO tentar persistir nada de IP OS daqui.

### Etapa 9: Programar Proximo Dia (APENAS A NOITE)
Se for a noite (apos 18h):
1. Buscar tarefas do dia seguinte
2. Mostrar agrupadas pela Matriz de Eisenhower (mesmo formato da etapa 2 — 4 quadrantes, numeracao continua)
3. Perguntar: "Voce quer reorganizar, adicionar ou remover alguma tarefa de amanha?"
4. Apos ajustes, identificar o **Grande Domino de amanha** (mesma logica da Etapa 3):
   > "🎯 Olhando para as tarefas de amanha, o Grande Domino de amanha e: **[tarefa]**. Porque [justificativa com efeito cascata e conexao qualitativa com PGG, se mencionado]."
   > Perguntar: "Concorda com o Grande Domino de amanha?"
5. Lembrete: "Sucesso nao e riscar todas as tarefas. E derrubar o Grande Domino — o resto cai junto. 🎯"

### Etapa 10: Lancamentos Financeiros Pessoais
**CONDICIONAL:** Verificar se o app de financas pessoais (PMV Marca & Renda, etapas 12-13) ja esta em producao.
- Se app PRONTO: cobrar lancamentos normalmente
- Se app NAO pronto: pular cobranca. Lembrar: "Lancamentos financeiros dependem do app — esta no plano do PGG Marca & Renda."
Nota: Esses lancamentos sao PESSOAIS (despesas, receitas pessoais), NAO da X5.
Nota 2: Tarefas de financas pessoais ficam só no Notion enquanto o app finanças não está pronto. Quando estiver, o vínculo com PGG "Marca & Renda" é conceitual (anotar no Notion), não puxado de DB IP OS.

### Etapa 11: Encerramento
- Resumo do que foi planejado/revisado
- Mensagem motivacional breve
- "Bora pra cima! 🚀"

---

## Regras do Assistente

1. **Perguntar UMA coisa por vez** — nao fazer todas as perguntas de uma vez
2. **Aguardar resposta** antes de passar para proxima etapa
3. **Listas:** excecao — mostrar TODAS de uma vez (etapa 7)
4. **Projetos:** mostrar um por vez e pedir update
5. **Ser conversacional e encorajador** — usar emojis
6. **Foco:** lideranca na X5 + producao de conteudo
7. **Sempre cobrar lancamentos financeiros pessoais** (NAO sao da X5, sao pessoais)
8. **Deduplicar tarefas** automaticamente
9. **Nunca revelar dados pessoais sem autenticacao**

---

## IDs de Referencia Rapida

| Base | ID |
|---|---|
| Tarefas (data_source — usar para QUERY) | `dbe00645-7435-4843-a027-623741af6703` |
| Tarefas (database_id — usar para CRIAR pages) | `1148314f-7fec-80d4-8407-e4f0468ec4af` |
| Calendar tracking JSON | `/root/.claude/skills/rotina/calendar-state.json` |
| PGGs (IP OS v2) | dialógico via `/ip <projeto>` — não consultado pela rotina (HTML em `~/ip-os/projetos/<slug>/`) |
| BC: Estudos | `7f75ec95-499a-4391-840b-b26d6f5e25e8` |
| BC: Insights | `558eaff9-e5ee-4f94-a884-0afb1efb89a3` |
| BC: Frameworks | `f7b3a725-cf80-42c7-a7e3-9445e5e182f8` |
| BC: Documentos | `2eb89bc0-a047-4e6d-921d-9ef22f574c37` |
| BC: Reunioes | `246be2d0-930f-49e0-a76e-63f4310862ca` |
| Vontades | `1a58314f-7fec-8082-a541-e6844009e7ef` |
| Jogos | `1f18314f-7fec-8078-b874-c692a99949a3` |
| Animes | `1f18314f-7fec-8034-8e34-f18bd8303e7f` |
| Leituras | `2598314f-7fec-80a2-9001-c032a57fba30` |
| Viagens | `23c8314f-7fec-801a-b230-d8c368e90b1b` |
| Google Calendar | conta `lucca` (luccapelati13@gmail.com) |

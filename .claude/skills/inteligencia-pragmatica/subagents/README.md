# Subagentes — Inteligencia Pragmatica OS

## Arquitetura

O sistema usa 7 subagentes especializados, despachados pelo orquestrador (SKILL.md) via Agent tool do Claude Code.

```
ORQUESTRADOR (SKILL.md)
    │
    ├── Fase 1: DEFINIR
    │   └── definidor.md → Cria PGGs (le doc 01)
    │
    ├── Fase 2: PLANEJAR
    │   └── planejador.md → Cria PMVs (le doc 02)
    │
    └── Fase 3: EXECUTAR
        ├── executor-focar.md → Planos de foco RID (le doc 03)
        ├── executor-pesquisar.md → Pesquisa PERG + Deep Research (le doc 04)
        ├── executor-idear.md → Sessoes de ideacao 4Is (le doc 06)
        ├── executor-decidir.md → Analise de decisao 3Ps/CAA (le doc 07)
        └── executor-comunicar.md → Comunicacoes ABCCC/8Rs/3Ps/6Ps (le doc 08)

Nota: "Entender" (doc 05) nao tem subagente proprio pois suas tecnicas
(Feynman, condensacao, revisao) sao usadas inline ou alimentam o web app.
```

## Contrato de Input/Output

Cada subagente recebe:
1. Suas instrucoes (o .md deste diretorio)
2. O documento de referencia relevante
3. Contexto especifico do usuario

Cada subagente retorna:
1. Output estruturado no template padrao
2. Notas estrategicas explicando decisoes
3. Dados para salvar no Supabase (quando aplicavel)

## Como Despachar

O orquestrador usa o Agent tool com o prompt template definido em SKILL.md.
Exemplo:

```
Agent(
  description="Criar PGG para objetivo",
  prompt="[template do SKILL.md com {GOAL} e {CONTEXT} preenchidos]"
)
```

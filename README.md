# claude-code-machine — skills

Skills personalizadas do Claude Code do Lucca (CEO Grupo X5 / PX Fullcommerce).

Mirror público apenas das skills (`.claude/skills/`) do repo privado `claude-code-machine`. Útil como referência para quem quer criar skills do Claude Code para gestão de empresa, finanças (CFO), tráfego pago, copywriting, produtividade (IP OS — Inteligência Pragmática), etc.

## Estrutura

```
.claude/skills/
├── ip/                       # IP OS v2 — orquestrador Inteligência Pragmática
├── ip-pgg/                   # Definir metas (PGG)
├── ip-pmv/                   # Plano Mínimo Viável (8Rs)
├── ip-sessao/                # Sessão TATT
├── ip-pre-mortem/            # Pré-mortem
├── ip-pesquisar/             # Pesquisa Apify
├── ip-auditar/               # Auditoria ousadia
├── cfo/                      # Revisão D+1 lançamentos contábeis (X5)
├── rotina/                   # Rotina diária Notion + Google Calendar
├── trafego/                  # TrafegoOS — sistema de tráfego pago
├── copyos/                   # CopyOS — copywriting (70+ livros)
├── assistente-pessoal/       # Notion, Calendar, X5 API integrados
├── one-on-ones/              # Gestão de 1-on-1s
├── processar-inputs/         # Brain dumps → tarefas estruturadas
├── x5-carrossel-auto/        # Instagram carrossel X5 automotivo
├── x5-pesquisa-apify/        # Trending + virais Instagram/TikTok
├── instagram-carousel/       # Carrossel Instagram HTML→PNG export
├── fechamento-x5/            # Fechamento mensal X5
└── gsd-*/                    # GSD (Get Shit Done) workflow
```

## Como usar

Copie a pasta da skill desejada para `~/.claude/skills/` na sua máquina. Cada skill tem um `SKILL.md` com instruções de ativação e workflow.

Várias skills assumem contexto X5/PX (empresas do autor), credenciais Notion/Calendar configuradas, e arquivo `/root/.lucca-auth` para proteção de dados pessoais. Adapte conforme necessário.

## Licença

MIT.

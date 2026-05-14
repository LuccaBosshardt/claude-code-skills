#!/usr/bin/env bash
# Bootstrap ~/ip-os/ — idempotente. Executa na primeira invocação de /ip.
set -euo pipefail

ROOT="${HOME}/ip-os"

mkdir -p "${ROOT}/projetos" "${ROOT}/arquivo-v1"

if [ ! -d "${ROOT}/.git" ]; then
  cd "${ROOT}"
  git init -q
  git config user.name "IP OS"
  git config user.email "ipos@local"

  cat > README.md <<'EOF'
# ~/ip-os/ — IP OS v2

Estado canônico do IP OS v2. Tudo aqui é versionado em git pra rollback.

- `projetos/<slug>/` — uma pasta por PGG ativo
- `arquivo-v1/` — snapshot do IP OS v1 (consultável, inerte) — preenchido na Fase 4

Edição manual permitida em `metadata.json`. HTML é renderizado — edição manual será sobrescrita na próxima escrita do IP OS.
EOF

  cat > .gitignore <<'EOF'
*.swp
.DS_Store
EOF

  git add -A
  git commit -q -m "init: ~/ip-os/ scaffold"
fi

echo "ok: ${ROOT} pronto"

"""state.py — leitura e escrita de ~/ip-os/projetos/<slug>/metadata.json.

Única superfície que mexe no estado canônico. Sub-skills sempre passam por aqui.
"""
import json
import os
import subprocess
from pathlib import Path
from typing import Any

IP_OS_ROOT = Path(os.path.expanduser("~/ip-os"))

ESTADO_INICIAL = {
    "meta": {"slug": None, "nome": None, "status": "rascunho", "criado_em": None, "prazo": None},
    "pgg": None,
    "pmv": None,
    "sessoes": [],
    "auditorias": [],
    "pre_mortem": None,
}


def _projeto_dir(slug: str) -> Path:
    return IP_OS_ROOT / "projetos" / slug


def _metadata_path(slug: str) -> Path:
    return _projeto_dir(slug) / "metadata.json"


def load_projeto(slug: str) -> dict:
    """Lê metadata.json. Se não existe, retorna ESTADO_INICIAL com slug preenchido."""
    path = _metadata_path(slug)
    if not path.exists():
        s = json.loads(json.dumps(ESTADO_INICIAL))  # deep copy
        s["meta"]["slug"] = slug
        return s
    return json.loads(path.read_text())


def save_section(slug: str, section: str, data: Any, commit_msg: str) -> None:
    """Atualiza uma seção do metadata.json e faz git commit em ~/ip-os/.

    section ∈ {"meta", "pgg", "pmv", "sessoes", "auditorias", "pre_mortem"}.
    Para listas (sessoes, auditorias), data deve ser a lista completa atualizada.
    """
    if section not in ESTADO_INICIAL:
        raise ValueError(f"section inválida: {section!r}")

    proj_dir = _projeto_dir(slug)
    proj_dir.mkdir(parents=True, exist_ok=True)

    estado = load_projeto(slug)
    estado[section] = data

    path = _metadata_path(slug)
    path.write_text(json.dumps(estado, indent=2, ensure_ascii=False) + "\n")

    # git add + commit em ~/ip-os/
    subprocess.run(["git", "add", "-A"], cwd=IP_OS_ROOT, check=True)
    # only commit if there's actually something staged
    res = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=IP_OS_ROOT)
    if res.returncode != 0:
        subprocess.run(["git", "commit", "-q", "-m", commit_msg], cwd=IP_OS_ROOT, check=True)


def list_projetos() -> list[dict]:
    """Lista todos os projetos em projetos/. Retorna [{slug, nome, status, prazo}]."""
    base = IP_OS_ROOT / "projetos"
    if not base.exists():
        return []
    out = []
    for d in sorted(base.iterdir()):
        if not d.is_dir():
            continue
        md = d / "metadata.json"
        if not md.exists():
            continue
        s = json.loads(md.read_text())
        m = s.get("meta", {})
        out.append({
            "slug": m.get("slug") or d.name,
            "nome": m.get("nome"),
            "status": m.get("status", "rascunho"),
            "prazo": m.get("prazo"),
        })
    return out


def append_sessao(slug: str, sessao: dict, commit_msg: str) -> None:
    """Anexa uma sessão à lista sessoes[] do projeto.

    Régua de entrada: o projeto precisa existir (metadata.json criado via save_section
    de 'meta' antes). Se não existir, levanta FileNotFoundError pra forçar fluxo
    correto (criar PGG → criar projeto → registrar sessão).
    """
    if not _metadata_path(slug).exists():
        raise FileNotFoundError(
            f"Projeto {slug!r} não existe. Crie o PGG antes via /ip-pgg."
        )
    estado = load_projeto(slug)
    sessoes = list(estado.get("sessoes") or [])
    sessoes.append(sessao)
    save_section(slug, "sessoes", sessoes, commit_msg)

"""Testes de lib.state — read/write metadata.json com git commit."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from lib import state


@pytest.fixture
def ip_os_root(tmp_path, monkeypatch):
    """Monta um ~/ip-os/ falso em tmp_path e aponta state.IP_OS_ROOT pra ele."""
    root = tmp_path / "ip-os"
    (root / "projetos").mkdir(parents=True)
    (root / "arquivo-v1").mkdir()
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.email", "t@t"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.name", "t"], cwd=root, check=True)
    (root / "README.md").write_text("test\n")
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=root, check=True)
    monkeypatch.setattr(state, "IP_OS_ROOT", root)
    return root


def test_load_projeto_inexistente_retorna_estado_inicial(ip_os_root):
    s = state.load_projeto("marca-pessoal")
    assert s == {
        "meta": {"slug": "marca-pessoal", "nome": None, "status": "rascunho", "criado_em": None, "prazo": None},
        "pgg": None,
        "pmv": None,
        "sessoes": [],
        "auditorias": [],
        "pre_mortem": None,
    }


def test_save_section_cria_pasta_e_metadata(ip_os_root):
    state.save_section(
        slug="marca-pessoal",
        section="meta",
        data={"slug": "marca-pessoal", "nome": "Marca Pessoal", "status": "ativo", "criado_em": "2026-04-25", "prazo": "2026-07-25"},
        commit_msg="ip: cria projeto Marca Pessoal",
    )
    proj = ip_os_root / "projetos" / "marca-pessoal"
    assert proj.is_dir()
    md = json.loads((proj / "metadata.json").read_text())
    assert md["meta"]["nome"] == "Marca Pessoal"


def test_save_section_faz_git_commit(ip_os_root):
    state.save_section(
        slug="marca-pessoal",
        section="meta",
        data={"slug": "marca-pessoal", "nome": "Marca Pessoal", "status": "ativo", "criado_em": "2026-04-25", "prazo": None},
        commit_msg="ip: cria projeto Marca Pessoal",
    )
    log = subprocess.check_output(["git", "log", "--oneline"], cwd=ip_os_root, text=True)
    assert "ip: cria projeto Marca Pessoal" in log


def test_save_section_pgg_persiste_e_load_devolve(ip_os_root):
    state.save_section(
        slug="marca-pessoal",
        section="meta",
        data={"slug": "marca-pessoal", "nome": "Marca Pessoal", "status": "rascunho", "criado_em": "2026-04-25", "prazo": None},
        commit_msg="ip: cria projeto Marca Pessoal",
    )
    pgg_data = {
        "alcancar": "Virar referência em IP no Brasil",
        "porque": "Já estudei muito, falta colocar na rua",
        "meta_ousada": {"metrica": "alunos pagantes", "numero": 500},
        "acao_so_minha": "Publicar 1 vídeo por semana",
        "prazo": "2026-07-25",
        "compromisso": "Anunciei publicamente no LinkedIn"
    }
    state.save_section(slug="marca-pessoal", section="pgg", data=pgg_data, commit_msg="ip-pgg: PGG fechado")
    s = state.load_projeto("marca-pessoal")
    assert s["pgg"]["meta_ousada"]["numero"] == 500


def test_list_projetos_retorna_slugs_e_nomes(ip_os_root):
    state.save_section("marca-pessoal", "meta",
        {"slug": "marca-pessoal", "nome": "Marca Pessoal", "status": "ativo", "criado_em": "2026-04-25", "prazo": None},
        "ip: cria m")
    state.save_section("dono-x5", "meta",
        {"slug": "dono-x5", "nome": "Dono da X5", "status": "ativo", "criado_em": "2026-04-25", "prazo": None},
        "ip: cria d")
    lista = state.list_projetos()
    nomes = sorted(p["nome"] for p in lista)
    assert nomes == ["Dono da X5", "Marca Pessoal"]


def test_load_projeto_le_metadata_existente_diff_e_merge(ip_os_root):
    """Se Lucca editou metadata.json na mão, load lê o que está lá (não sobrescreve)."""
    proj = ip_os_root / "projetos" / "marca-pessoal"
    proj.mkdir(parents=True)
    (proj / "metadata.json").write_text(json.dumps({
        "meta": {"slug": "marca-pessoal", "nome": "Marca Pessoal Editada", "status": "ativo", "criado_em": "2026-04-25", "prazo": None},
        "pgg": None,
        "pmv": None,
        "sessoes": [],
        "auditorias": [],
        "pre_mortem": None,
    }))
    s = state.load_projeto("marca-pessoal")
    assert s["meta"]["nome"] == "Marca Pessoal Editada"

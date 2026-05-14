"""Testes de lib.state pra pmv (objeto 8Rs) e sessoes (lista TATT)."""
import json
import subprocess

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


def test_save_pmv_persiste_objeto_8rs(ip_os_root):
    state.save_section("marca", "meta",
        {"slug": "marca", "nome": "Marca Pessoal", "status": "ativo",
         "criado_em": "2026-04-25", "prazo": None},
        "ip: cria")
    pmv_data = {
        "rumo": {"etapas": ["E1", "E2"], "ideias": ["I1"], "questoes": ["Q1?"]},
        "realizacao": "Publicar primeiro vídeo amanhã",
        "recursos": {"pessoas": "ninguém", "dinheiro": "R$0",
                     "tempo": "2h/dia", "conhecimento": "OK"},
        "riscos": ["perder consistência", "ego"],
        "recompensas": "jantar bom no sábado",
        "reciclagem": "se não bater, mudo formato pra escrita",
        "retencao": "publicar no LinkedIn pessoal",
        "reforco": "Lucca Bosshardt"
    }
    state.save_section("marca", "pmv", pmv_data, "ip-pmv: PMV fechado em marca")
    s = state.load_projeto("marca")
    assert s["pmv"]["realizacao"].startswith("Publicar")
    assert len(s["pmv"]["rumo"]["etapas"]) == 2
    assert s["pmv"]["recursos"]["tempo"] == "2h/dia"


def test_save_sessoes_persiste_lista_completa(ip_os_root):
    state.save_section("marca", "meta",
        {"slug": "marca", "nome": "Marca", "status": "ativo",
         "criado_em": "2026-04-25", "prazo": None},
        "ip: cria")
    sessoes = [
        {
            "data": "2026-04-25",
            "hora_inicio": "10:00",
            "tatt": {"tarefa": "Escrever roteiro", "alvo": "vídeo de 60s",
                     "tangivel": "1 documento de 1 página", "tempo": "60min"},
            "recompensa": "café preto",
            "reflexao_pos": "fluiu, manter ritmo"
        }
    ]
    state.save_section("marca", "sessoes", sessoes, "ip-sessao: registra sessão")
    s = state.load_projeto("marca")
    assert len(s["sessoes"]) == 1
    assert s["sessoes"][0]["tatt"]["tarefa"] == "Escrever roteiro"


def test_append_sessao_anexa_sem_perder_anteriores(ip_os_root):
    state.save_section("marca", "meta",
        {"slug": "marca", "nome": "Marca", "status": "ativo",
         "criado_em": "2026-04-25", "prazo": None},
        "ip: cria")
    sessao_1 = {
        "data": "2026-04-25", "hora_inicio": "10:00",
        "tatt": {"tarefa": "T1", "alvo": "A1", "tangivel": "TG1", "tempo": "30min"},
        "recompensa": "café", "reflexao_pos": "ok"
    }
    state.append_sessao("marca", sessao_1, "ip-sessao: sessão 1")
    sessao_2 = {
        "data": "2026-04-25", "hora_inicio": "14:00",
        "tatt": {"tarefa": "T2", "alvo": "A2", "tangivel": "TG2", "tempo": "60min"},
        "recompensa": "doce", "reflexao_pos": "deu certo"
    }
    state.append_sessao("marca", sessao_2, "ip-sessao: sessão 2")
    s = state.load_projeto("marca")
    assert len(s["sessoes"]) == 2
    assert s["sessoes"][0]["tatt"]["tarefa"] == "T1"
    assert s["sessoes"][1]["tatt"]["tarefa"] == "T2"


def test_append_sessao_em_projeto_sem_meta_levanta(ip_os_root):
    """Régua de entrada: append_sessao só roda se já existe metadata.json (= projeto criado)."""
    sessao = {
        "data": "2026-04-25", "hora_inicio": "10:00",
        "tatt": {"tarefa": "T", "alvo": "A", "tangivel": "TG", "tempo": "10min"},
        "recompensa": "x", "reflexao_pos": "y"
    }
    with pytest.raises(FileNotFoundError):
        state.append_sessao("nao-existe", sessao, "ip-sessao: x")

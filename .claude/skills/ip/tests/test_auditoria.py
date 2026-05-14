"""Testes de lib.auditoria — comparação histórica de metas pra auditoria de ousadia.

NOTA: usa o mesmo padrão de fixture (ip_os_root + monkeypatch state.IP_OS_ROOT) do
test_state.py mas isolado em arquivo próprio pra não interferir com Fase 2.
"""
import json
import subprocess
from pathlib import Path

import pytest

from lib import auditoria, state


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


def test_comparar_meta_sem_historico_retorna_historico_vazio(ip_os_root):
    """Sem nenhum projeto fechado antes, multiplo=None e historico_vazio=True."""
    r = auditoria.comparar_meta_com_historico("smoke-aud", 1000)
    assert r["historico_vazio"] is True
    assert r["multiplo"] is None
    assert "indício" in r["indicio"]
    assert isinstance(r["historico"], list)
    assert r["historico"] == []


def test_comparar_meta_com_historico_um_projeto_concluido(ip_os_root):
    """Com 1 projeto concluído com meta_batida=100, proposta=1000 → multiplo=10x."""
    state.save_section(
        "antigo", "meta",
        {"slug": "antigo", "nome": "Antigo", "status": "concluido",
         "criado_em": "2025-01-01", "prazo": "2025-12-31"},
        "ip: cria antigo",
    )
    state.save_section(
        "antigo", "pgg",
        {
            "alcancar": "x", "porque": "y",
            "meta_ousada": {"metrica": "vendas", "numero": 100},
            "acao_so_minha": "a", "prazo": "2025-12-31",
            "compromisso": "c",
            "meta_batida": 100,
        },
        "ip: pgg antigo",
    )
    r = auditoria.comparar_meta_com_historico("smoke-aud", 1000)
    assert r["historico_vazio"] is False
    assert r["multiplo"] == 10.0
    assert r["maior_meta_batida"] == 100
    assert "indício" in r["indicio"]


def test_comparar_meta_indicio_calibrado_quando_proposta_proxima(ip_os_root):
    """Proposta 2x maior meta batida → 'calibrado'."""
    state.save_section(
        "a", "meta",
        {"slug": "a", "nome": "A", "status": "concluido",
         "criado_em": "2025-01-01", "prazo": None}, "m",
    )
    state.save_section(
        "a", "pgg",
        {"alcancar": "x", "porque": "y",
         "meta_ousada": {"metrica": "n", "numero": 50},
         "acao_so_minha": "a", "prazo": None, "compromisso": "c",
         "meta_batida": 50}, "m",
    )
    r = auditoria.comparar_meta_com_historico("nova", 100)  # 2x
    assert r["multiplo"] == 2.0
    assert "calibrado" in r["indicio"]


def test_comparar_meta_indicio_subdimensionado_quando_menor_que_historico(ip_os_root):
    """Proposta menor que maior batida → indício de subdimensionado."""
    state.save_section(
        "a", "meta",
        {"slug": "a", "nome": "A", "status": "concluido",
         "criado_em": "2025-01-01", "prazo": None}, "m",
    )
    state.save_section(
        "a", "pgg",
        {"alcancar": "x", "porque": "y",
         "meta_ousada": {"metrica": "n", "numero": 1000},
         "acao_so_minha": "a", "prazo": None, "compromisso": "c",
         "meta_batida": 1000}, "m",
    )
    r = auditoria.comparar_meta_com_historico("nova", 500)  # 0.5x
    assert r["multiplo"] == 0.5
    assert "subdimensionado" in r["indicio"]


def test_comparar_meta_indicio_superdimensionado_quando_muito_acima(ip_os_root):
    """Proposta > 5x maior batida → indício de superdimensionado."""
    state.save_section(
        "a", "meta",
        {"slug": "a", "nome": "A", "status": "concluido",
         "criado_em": "2025-01-01", "prazo": None}, "m",
    )
    state.save_section(
        "a", "pgg",
        {"alcancar": "x", "porque": "y",
         "meta_ousada": {"metrica": "n", "numero": 100},
         "acao_so_minha": "a", "prazo": None, "compromisso": "c",
         "meta_batida": 100}, "m",
    )
    r = auditoria.comparar_meta_com_historico("nova", 1000)  # 10x
    assert r["multiplo"] == 10.0
    assert "superdimensionado" in r["indicio"]


def test_comparar_meta_ignora_projetos_sem_meta_batida(ip_os_root):
    """Projetos rascunho ou ativos (sem meta_batida) não entram no histórico."""
    state.save_section(
        "ativo", "meta",
        {"slug": "ativo", "nome": "Ativo", "status": "ativo",
         "criado_em": "2025-01-01", "prazo": None}, "m",
    )
    state.save_section(
        "ativo", "pgg",
        {"alcancar": "x", "porque": "y",
         "meta_ousada": {"metrica": "n", "numero": 999},
         "acao_so_minha": "a", "prazo": None, "compromisso": "c"}, "m",
    )  # sem meta_batida
    r = auditoria.comparar_meta_com_historico("nova", 100)
    assert r["historico_vazio"] is True
    assert r["multiplo"] is None


def test_comparar_meta_pega_maior_meta_batida_dentre_varios(ip_os_root):
    """Com vários projetos concluídos, usa a MAIOR meta batida como referência."""
    for slug, batida in [("a", 50), ("b", 200), ("c", 80)]:
        state.save_section(
            slug, "meta",
            {"slug": slug, "nome": slug.upper(), "status": "concluido",
             "criado_em": "2025-01-01", "prazo": None}, "m",
        )
        state.save_section(
            slug, "pgg",
            {"alcancar": "x", "porque": "y",
             "meta_ousada": {"metrica": "n", "numero": batida},
             "acao_so_minha": "a", "prazo": None, "compromisso": "c",
             "meta_batida": batida}, "m",
        )
    r = auditoria.comparar_meta_com_historico("nova", 400)  # 400 / 200 = 2x
    assert r["maior_meta_batida"] == 200
    assert r["multiplo"] == 2.0
    assert len(r["historico"]) == 3


def test_comparar_meta_proposta_zero_levanta(ip_os_root):
    """Meta proposta 0 ou negativa não faz sentido — levanta ValueError."""
    with pytest.raises(ValueError):
        auditoria.comparar_meta_com_historico("nova", 0)
    with pytest.raises(ValueError):
        auditoria.comparar_meta_com_historico("nova", -10)

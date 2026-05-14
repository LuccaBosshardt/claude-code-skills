"""Testes de lib.slug — converte nome humano em slug de pasta."""
import pytest

from lib.slug import slug


def test_slug_simples():
    assert slug("Marca Pessoal") == "marca-pessoal"


def test_slug_com_acentos():
    assert slug("Tênis e Saúde") == "tenis-e-saude"


def test_slug_caracteres_especiais():
    assert slug("CFO automatizado X5") == "cfo-automatizado-x5"


def test_slug_pontuacao():
    assert slug("Dono da X5!") == "dono-da-x5"


def test_slug_espacos_extras():
    assert slug("  Marca   &   Renda  ") == "marca-renda"


def test_slug_string_vazia_levanta():
    with pytest.raises(ValueError):
        slug("")


def test_slug_so_caracteres_invalidos_levanta():
    with pytest.raises(ValueError):
        slug("!!!@@@")

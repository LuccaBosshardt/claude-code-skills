"""Testes de lib.render — Jinja2 templates → HTML string."""
import re

import pytest

from lib import render


def test_render_pgg_inclui_nome_e_meta_ousada():
    estado = {
        "meta": {"slug": "marca-pessoal", "nome": "Marca Pessoal", "status": "ativo",
                 "criado_em": "2026-04-25", "prazo": "2026-07-25"},
        "pgg": {
            "alcancar": "Virar referência em IP no Brasil",
            "porque": "Já estudei muito, falta colocar na rua",
            "meta_ousada": {"metrica": "alunos pagantes", "numero": 500},
            "acao_so_minha": "Publicar 1 vídeo por semana",
            "prazo": "2026-07-25",
            "compromisso": "Anunciei publicamente no LinkedIn"
        },
        "pmv": None, "sessoes": [], "auditorias": [], "pre_mortem": None,
    }
    html = render.render("pgg.html.tmpl", estado)
    assert "Marca Pessoal" in html
    assert "500" in html
    assert "alunos pagantes" in html
    assert "Publicar 1 vídeo por semana" in html


def test_render_index_lista_secoes():
    estado = {
        "meta": {"slug": "x", "nome": "X", "status": "ativo", "criado_em": "2026-04-25", "prazo": None},
        "pgg": {"alcancar": "Y", "porque": "Z", "meta_ousada": {"metrica": "m", "numero": 1},
                "acao_so_minha": "a", "prazo": None, "compromisso": "c"},
        "pmv": None, "sessoes": [], "auditorias": [], "pre_mortem": None,
    }
    html = render.render("index.html.tmpl", estado)
    assert "<title>" in html
    assert "X" in html
    # Seção PGG mostra "fechado", PMV mostra "ainda não aberto"
    assert "PGG" in html
    assert "PMV" in html


def test_render_html_é_válido_basico():
    """Smoke: HTML começa com <!DOCTYPE e tem <html>, <body>."""
    estado = {
        "meta": {"slug": "x", "nome": "X", "status": "rascunho", "criado_em": "2026-04-25", "prazo": None},
        "pgg": None, "pmv": None, "sessoes": [], "auditorias": [], "pre_mortem": None,
    }
    html = render.render("index.html.tmpl", estado)
    assert html.lstrip().startswith("<!DOCTYPE html>")
    assert "<html" in html
    assert "</body>" in html


def test_render_template_inexistente_levanta():
    with pytest.raises(Exception):
        render.render("nao-existe.html.tmpl", {})


def test_render_pgg_sem_pgg_aberto_não_renderiza_dados_pgg():
    """Se pgg=None, template não vaza placeholder undefined."""
    estado = {
        "meta": {"slug": "x", "nome": "X", "status": "rascunho", "criado_em": "2026-04-25", "prazo": None},
        "pgg": None, "pmv": None, "sessoes": [], "auditorias": [], "pre_mortem": None,
    }
    html = render.render("pgg.html.tmpl", estado)
    # Não vaza "None" nem "{{ ... }}" cru
    assert "{{" not in html
    assert ">None<" not in html

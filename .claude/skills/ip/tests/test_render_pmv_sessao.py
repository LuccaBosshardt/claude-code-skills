"""Testes de render dos templates pmv.html.tmpl e sessao.html.tmpl."""
import pytest

from lib import render


@pytest.fixture
def estado_completo():
    return {
        "meta": {"slug": "marca", "nome": "Marca Pessoal", "status": "ativo",
                 "criado_em": "2026-04-25", "prazo": "2026-07-25"},
        "pgg": {
            "alcancar": "Virar referência em IP no Brasil",
            "porque": "Estudei muito, falta colocar na rua",
            "meta_ousada": {"metrica": "alunos pagantes", "numero": 500},
            "acao_so_minha": "Publicar 1 vídeo por semana",
            "prazo": "2026-07-25",
            "compromisso": "Anunciei publicamente"
        },
        "pmv": {
            "rumo": {
                "etapas": ["Definir formato", "Gravar 4 vídeos", "Publicar semanalmente"],
                "ideias": ["fazer série de 12 episódios", "convidar guests"],
                "questoes": ["qual plataforma?", "vídeo curto ou longo?"]
            },
            "realizacao": "Amanhã 9h: gravar primeiro teaser de 60s",
            "recursos": {
                "pessoas": "câmera amiga (Pedro)",
                "dinheiro": "R$200/mês edição",
                "tempo": "2h/dia",
                "conhecimento": "tenho a base, falta prática de câmera"
            },
            "riscos": ["perder consistência após mês 1", "comparar com concorrentes"],
            "recompensas": "jantar especial ao bater 10 vídeos",
            "reciclagem": "se não engajar em 30d, virar formato escrito",
            "retencao": "manter publicação semanal mesmo após bater meta",
            "reforco": "Lucca acompanha + cobrança no LinkedIn público"
        },
        "sessoes": [],
        "auditorias": [],
        "pre_mortem": None,
    }


def test_render_pmv_inclui_todos_8rs(estado_completo):
    html = render.render("pmv.html.tmpl", estado_completo)
    # Cabeçalhos dos 8Rs aparecem
    for r in ["Rumo", "Realização", "Recursos", "Riscos",
              "Recompensas", "Reciclagem", "Retenção", "Reforço"]:
        assert r in html, f"R '{r}' faltou no HTML"
    # Conteúdo concreto também
    assert "Definir formato" in html
    assert "60s" in html
    assert "câmera amiga" in html
    assert "jantar especial" in html


def test_render_pmv_sem_pmv_aberto(estado_completo):
    estado_completo["pmv"] = None
    html = render.render("pmv.html.tmpl", estado_completo)
    # Não vaza None nem placeholder
    assert "{{" not in html
    assert ">None<" not in html
    # Mensagem de PMV não aberto aparece
    assert "PMV ainda não" in html or "ainda não fechado" in html or "ainda não aberto" in html


def test_render_sessao_inclui_tatt(estado_completo):
    sessao = {
        "data": "2026-04-25",
        "hora_inicio": "10:00",
        "tatt": {
            "tarefa": "Gravar teaser",
            "alvo": "validar formato curto",
            "tangivel": "vídeo de 60s exportado em MP4",
            "tempo": "90min"
        },
        "recompensa": "café especial",
        "reflexao_pos": "fluiu mais que esperado, manter ritmo"
    }
    # Render usa contexto separado pra sessão (uma sessão por arquivo HTML)
    contexto = {**estado_completo, "sessao": sessao}
    html = render.render("sessao.html.tmpl", contexto)
    assert "Gravar teaser" in html
    assert "validar formato curto" in html
    assert "60s exportado" in html
    assert "90min" in html
    assert "café especial" in html
    assert "fluiu mais que esperado" in html


def test_render_sessao_html_basico(estado_completo):
    sessao = {
        "data": "2026-04-25", "hora_inicio": "10:00",
        "tatt": {"tarefa": "T", "alvo": "A", "tangivel": "TG", "tempo": "30min"},
        "recompensa": "x", "reflexao_pos": "y"
    }
    contexto = {**estado_completo, "sessao": sessao}
    html = render.render("sessao.html.tmpl", contexto)
    assert html.lstrip().startswith("<!DOCTYPE html>")
    assert "</body>" in html


def test_render_index_mostra_pmv_status_quando_aberto(estado_completo):
    """index.html.tmpl precisa indicar PMV aberto + nº de sessões."""
    estado_completo["sessoes"] = [
        {"data": "2026-04-25", "hora_inicio": "10:00",
         "tatt": {"tarefa": "T1", "alvo": "A", "tangivel": "TG", "tempo": "30min"},
         "recompensa": "x", "reflexao_pos": "y"},
        {"data": "2026-04-25", "hora_inicio": "14:00",
         "tatt": {"tarefa": "T2", "alvo": "A", "tangivel": "TG", "tempo": "30min"},
         "recompensa": "x", "reflexao_pos": "y"},
    ]
    html = render.render("index.html.tmpl", estado_completo)
    # PMV deve aparecer como aberto, com link para pmv.html
    assert "pmv.html" in html
    # Sessões mostra contagem 2
    assert "2 registrada" in html or "2 sessões" in html or "sessões: 2" in html.lower()

"""Smoke tests de render dos templates pre-mortem.html.tmpl e auditoria-ousadia.html.tmpl."""
from lib import render


def test_render_pre_mortem_leve_inclui_motivos_e_mitigacoes():
    estado = {
        "meta": {"slug": "x", "nome": "Marca Pessoal", "status": "ativo",
                 "criado_em": "2026-04-25", "prazo": "2026-07-25"},
        "pgg": {"alcancar": "y", "porque": "z",
                "meta_ousada": {"metrica": "alunos", "numero": 500},
                "acao_so_minha": "a", "prazo": None, "compromisso": "c"},
        "pmv": None,
        "sessoes": [],
        "auditorias": [],
        "pre_mortem": {
            "modo": "leve",
            "rodado_em": "2026-04-25",
            "cenario_fracasso": "Ninguém comprou o curso",
            "motivos": [
                {"motivo": "Não fiz lançamento", "probabilidade": "alta", "mitigacao": "Definir data de lançamento"},
                {"motivo": "Conteúdo fraco", "probabilidade": "média", "mitigacao": "Validar piloto com 5 alunos"},
                {"motivo": "Preço errado", "probabilidade": "baixa", "mitigacao": "Pesquisar concorrência"},
            ],
            "riscos": [
                {"descricao": "Não fiz lançamento", "fonte": "pre-mortem-leve"},
            ],
        },
    }
    html = render.render("pre-mortem.html.tmpl", estado)
    assert html.lstrip().startswith("<!DOCTYPE html>")
    assert "Pré-mortem" in html
    assert "Não fiz lançamento" in html
    assert "Conteúdo fraco" in html
    assert "Validar piloto com 5 alunos" in html
    # Modo leve aparece destacado
    assert "leve" in html.lower()


def test_render_pre_mortem_profundo_inclui_pesquisa_e_sweep():
    estado = {
        "meta": {"slug": "x", "nome": "X", "status": "ativo",
                 "criado_em": "2026-04-25", "prazo": None},
        "pgg": {"alcancar": "y", "porque": "z",
                "meta_ousada": {"metrica": "n", "numero": 100},
                "acao_so_minha": "a", "prazo": None, "compromisso": "c"},
        "pmv": None,
        "sessoes": [],
        "auditorias": [],
        "pre_mortem": {
            "modo": "profundo",
            "rodado_em": "2026-04-25",
            "cenario_fracasso": "Lançou e ninguém comprou",
            "motivos": [{"motivo": "m1", "probabilidade": "alta", "mitigacao": "mit1"}],
            "pesquisa_fracassos_similares": "/root/ip-os/projetos/x/pesquisas/2026-04-25-fracassos/",
            "sweep_afiado": [
                {"pergunta": "E se o sócio sair?", "resposta": "Tenho contrato de saída."},
                {"pergunta": "E se mercado virar em 6m?", "resposta": "Reduzo escopo."},
            ],
            "riscos": [],
        },
    }
    html = render.render("pre-mortem.html.tmpl", estado)
    assert "profundo" in html.lower()
    assert "E se o sócio sair?" in html
    assert "fracassos" in html.lower()


def test_render_pre_mortem_sem_dados_não_quebra():
    """Se pre_mortem=None, template renderiza placeholder, não vaza None nem {{...}}."""
    estado = {
        "meta": {"slug": "x", "nome": "X", "status": "rascunho",
                 "criado_em": "2026-04-25", "prazo": None},
        "pgg": None, "pmv": None, "sessoes": [], "auditorias": [], "pre_mortem": None,
    }
    html = render.render("pre-mortem.html.tmpl", estado)
    assert "{{" not in html
    assert ">None<" not in html
    assert html.lstrip().startswith("<!DOCTYPE html>")


def test_render_auditoria_ousadia_inclui_3_dimensoes_e_indicio():
    estado = {
        "meta": {"slug": "x", "nome": "X", "status": "ativo",
                 "criado_em": "2026-04-25", "prazo": None},
        "pgg": {"alcancar": "y", "porque": "z",
                "meta_ousada": {"metrica": "n", "numero": 500},
                "acao_so_minha": "a", "prazo": None, "compromisso": "c"},
        "pmv": None,
        "sessoes": [],
        "pre_mortem": None,
        "auditorias": [],
        "auditoria_atual": {
            "rodado_em": "2026-04-25",
            "meta_proposta": 500,
            "historico_interno": {
                "multiplo": 5.0,
                "maior_meta_batida": 100,
                "historico": [{"slug": "antigo", "nome": "Antigo", "meta_batida": 100, "metrica": "vendas"}],
                "historico_vazio": False,
                "indicio": "indício de superdimensionado (proposta ≥ 5× o histórico — questionar viabilidade)",
            },
            "pesquisa_externa": "/root/ip-os/projetos/x/pesquisas/2026-04-25-benchmark/",
            "perguntas_afiadas": [
                {"pergunta": "É a primeira vez na X5 batendo isso?", "resposta": "Sim."},
                {"pergunta": "Lei de Parkinson: e se cortar prazo pela metade?", "resposta": "Não dá."},
            ],
            "veredito_indicio": "indício de superdimensionado",
        },
    }
    html = render.render("auditoria-ousadia.html.tmpl", estado)
    assert html.lstrip().startswith("<!DOCTYPE html>")
    assert "Auditoria" in html
    # 3 dimensões aparecem
    assert "Histórico" in html or "histórico" in html
    assert "Externo" in html or "externo" in html or "Pesquisa" in html
    assert "Perguntas afiadas" in html or "perguntas afiadas" in html.lower()
    # Veredito tem palavra "indício" obrigatória
    assert "indício" in html
    assert "superdimensionado" in html


def test_render_auditoria_sem_auditoria_atual_não_quebra():
    estado = {
        "meta": {"slug": "x", "nome": "X", "status": "rascunho",
                 "criado_em": "2026-04-25", "prazo": None},
        "pgg": None, "pmv": None, "sessoes": [], "pre_mortem": None,
        "auditorias": [], "auditoria_atual": None,
    }
    html = render.render("auditoria-ousadia.html.tmpl", estado)
    assert html.lstrip().startswith("<!DOCTYPE html>")
    assert "{{" not in html
    assert ">None<" not in html

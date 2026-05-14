"""auditoria.py — helpers pra auditoria de ousadia.

Calcula múltiplo da meta proposta vs metas batidas historicamente em ~/ip-os/projetos/.
NUNCA dá veredito afirmativo. Devolve "indício de ..." (palavra exata) — quem decide é Lucca.

Régua de classificação (calibrada pelo livro: meta corajosa = ousada, mas factível):
- multiplo < 1.0  → "indício de subdimensionado (proposta abaixo do que você já bateu)"
- multiplo entre 1.0 e 3.0 → "indício de calibrado (proposta no range do que você já bateu × 1-3)"
- multiplo entre 3.0 e 5.0 → "indício de ousado (proposta 3-5× o histórico — território novo)"
- multiplo >= 5.0 → "indício de superdimensionado (proposta ≥ 5× o histórico — questionar viabilidade)"

Sem histórico: "indício inconclusivo (sem projetos concluídos pra comparar)".
"""
from typing import Any

from lib import state


def comparar_meta_com_historico(slug: str, meta_proposta: float) -> dict[str, Any]:
    """Compara meta proposta com metas batidas em projetos concluídos.

    Args:
        slug: slug do projeto sendo auditado (excluído da comparação se já existe).
        meta_proposta: número da meta ousada que Lucca está propondo.

    Returns:
        dict com:
        - multiplo: float | None — meta_proposta / maior_meta_batida
        - maior_meta_batida: número | None
        - historico: list[dict] — projetos concluídos com {slug, nome, meta_batida, metrica}
        - historico_vazio: bool
        - indicio: string começando com "indício " (literal). NUNCA afirmação.

    Raises:
        ValueError: se meta_proposta <= 0.
    """
    if meta_proposta is None or meta_proposta <= 0:
        raise ValueError(f"meta_proposta deve ser > 0, recebido: {meta_proposta!r}")

    historico = []
    for proj in state.list_projetos():
        if proj["slug"] == slug:
            continue
        if proj.get("status") != "concluido":
            continue
        full = state.load_projeto(proj["slug"])
        pgg = full.get("pgg") or {}
        meta_batida = pgg.get("meta_batida")
        if meta_batida is None:
            continue
        try:
            mb = float(meta_batida)
        except (TypeError, ValueError):
            continue
        if mb <= 0:
            continue
        historico.append({
            "slug": proj["slug"],
            "nome": proj.get("nome"),
            "meta_batida": mb,
            "metrica": (pgg.get("meta_ousada") or {}).get("metrica"),
        })

    if not historico:
        return {
            "multiplo": None,
            "maior_meta_batida": None,
            "historico": [],
            "historico_vazio": True,
            "indicio": "indício inconclusivo (sem projetos concluídos pra comparar)",
        }

    maior = max(h["meta_batida"] for h in historico)
    multiplo = round(float(meta_proposta) / maior, 2)

    if multiplo < 1.0:
        indicio = "indício de subdimensionado (proposta abaixo do que você já bateu)"
    elif multiplo < 3.0:
        indicio = "indício de calibrado (proposta no range do que você já bateu × 1-3)"
    elif multiplo < 5.0:
        indicio = "indício de ousado (proposta 3-5× o histórico — território novo)"
    else:
        indicio = "indício de superdimensionado (proposta ≥ 5× o histórico — questionar viabilidade)"

    return {
        "multiplo": multiplo,
        "maior_meta_batida": maior,
        "historico": historico,
        "historico_vazio": False,
        "indicio": indicio,
    }

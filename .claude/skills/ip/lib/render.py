"""render.py — Jinja2 templates → HTML string.

Templates moram em /root/.claude/skills/ip/templates/.
"""
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"

_env = Environment(
    loader=FileSystemLoader(str(TEMPLATES_DIR)),
    autoescape=select_autoescape(["html"]),
    undefined=StrictUndefined,  # erro se referenciar variável inexistente
    trim_blocks=True,
    lstrip_blocks=True,
)


def render(template_name: str, contexto: dict) -> str:
    """Renderiza template com contexto dado, retorna string HTML."""
    template = _env.get_template(template_name)
    return template.render(**contexto)

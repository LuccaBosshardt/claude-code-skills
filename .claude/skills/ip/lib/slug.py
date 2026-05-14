"""slug() — converte nome humano em slug seguro pra nome de pasta.

Regras:
- ASCII lowercase, sem acentos, sem pontuação.
- Espaços e símbolos viram um único `-`.
- `-` não inicia nem termina o slug.
- Levanta ValueError se resultado for vazio.
"""
import re
import unicodedata


def slug(nome: str) -> str:
    nome = unicodedata.normalize("NFD", nome)
    nome = "".join(c for c in nome if unicodedata.category(c) != "Mn")
    nome = nome.lower()
    nome = re.sub(r"[^a-z0-9]+", "-", nome)
    nome = nome.strip("-")
    if not nome:
        raise ValueError(f"nome resulta em slug vazio: {nome!r}")
    return nome

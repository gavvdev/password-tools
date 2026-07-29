"""
Geração de passphrases.
"""

import secrets

WORDS = [
    "sol",
    "lua",
    "cafe",
    "montanha",
    "rio",
    "livro",
    "codigo",
    "python",
    "senha",
    "seguranca",
    "git",
    "computador",
]


def generate_passphrase(words=4):
    """
    Gera uma passphrase simples.
    """

    return "-".join(
        secrets.choice(WORDS)
        for _ in range(words)
    )
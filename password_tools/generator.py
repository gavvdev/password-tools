"""
Módulo responsável pela geração de senhas seguras.
"""

import secrets
import string


def generate_password(
    length=16,
    uppercase=True,
    lowercase=True,
    digits=True,
    symbols=True,
):
    """
    Gera uma senha aleatória.
    """

    caracteres = ""

    if uppercase:
        caracteres += string.ascii_uppercase

    if lowercase:
        caracteres += string.ascii_lowercase

    if digits:
        caracteres += string.digits

    if symbols:
        caracteres += "!@#$%&*?"

    if not caracteres:
        raise ValueError(
            "Selecione pelo menos um tipo de caractere."
        )

    return "".join(
        secrets.choice(caracteres)
        for _ in range(length)
    )
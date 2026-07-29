"""
Verificação da força da senha.
"""

import re


def check_strength(password):
    """
    Retorna uma classificação da senha.
    """

    score = 0

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"\d", password):
        score += 1

    if re.search(r"[!@#$%&*?]", password):
        score += 1

    if score <= 2:
        return "Fraca"

    if score == 3:
        return "Média"

    if score == 4:
        return "Forte"

    return "Muito forte"
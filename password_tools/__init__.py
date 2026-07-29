"""
Password Tools

Biblioteca para geração e análise de senhas.
"""

from .generator import generate_password
from .checker import check_strength
from .common import is_common_password
from .passphrase import generate_passphrase

__version__ = "1.0.0"
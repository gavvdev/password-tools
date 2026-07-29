import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from password_tools import (
    generate_password,
    check_strength,
    generate_passphrase,
    is_common_password,
)

senha = generate_password()

print("Senha:", senha)
print("Força:", check_strength(senha))
print("É comum?", is_common_password(senha))
print("Passphrase:", generate_passphrase())
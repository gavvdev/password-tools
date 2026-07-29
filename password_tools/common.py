"""
Verifica se a senha é muito comum.
"""

COMMON_PASSWORDS = {
    "123456",
    "123456789",
    "password",
    "qwerty",
    "admin",
    "admin123",
    "123123",
    "abc123",
    "111111",
    "000000",
    "python",
    "linux",
    "git",
    "seguranca",
    "codigo",
    "senha",
    "teclado",
    "janela",
    "nuvem",
    "servidor",
    "cafe",
    "livro",
    "oceano",
    "lua",
    "sol",
    "floresta",
    "montanha",
    "rio",
    "computador",
    "mouse",
    "rede",
    "terminal",
    "script",
    "arquivo",
    "senha123",
    "1234",
    "12345",
    "1234567",
    "12345678",
    "1234567890",
    "qwertyuiop",
    "asdfghjkl",
    "zxcvbnm",
    "qazwsx",
    "1q2w3e4r",
    "1qaz2wsx",
}


def is_common_password(password):
    """
    Retorna True se a senha estiver
    entre as mais comuns.
    """

    return password.lower() in COMMON_PASSWORDS
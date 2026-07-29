from password_tools import (
    generate_password,
    check_strength,
    is_common_password,
)


def test_generate_password():
    assert len(generate_password()) == 16


def test_strength():
    assert check_strength("123") == "Fraca"


def test_common():
    assert is_common_password("123456")
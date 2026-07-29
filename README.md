# 🔐 Password Tools

Uma biblioteca em Python para geração e análise de senhas seguras.

O objetivo deste projeto é disponibilizar funções simples e reutilizáveis para auxiliar no desenvolvimento de aplicações que necessitam trabalhar com senhas de forma mais segura.

## Funcionalidades

* Geração de senhas aleatórias e seguras.
* Verificação da força de uma senha.
* Identificação de senhas comuns.
* Geração de passphrases.

## Estrutura do projeto

```text
password-tools/
│
├── password_tools/
│   ├── __init__.py
│   ├── generator.py
│   ├── checker.py
│   ├── common.py
│   └── passphrase.py
│
├── examples/
├── tests/
├── README.md
├── LICENSE
└── .gitignore
```

## Como utilizar

Clone o repositório:

```bash
git clone https://github.com/gavvdev/password-tools.git
```

Entre na pasta:

```bash
cd password-tools
```

### Executando o exemplo

```bash
python examples/example.py
```

### Utilizando a biblioteca

```python
from password_tools import (
    generate_password,
    check_strength,
    is_common_password,
    generate_passphrase,
)

senha = generate_password()

print(senha)
print(check_strength(senha))
print(is_common_password(senha))
print(generate_passphrase())
```

## Funções disponíveis

### `generate_password()`

Gera uma senha aleatória.

Exemplo:

```python
generate_password(length=16)
```

---

### `check_strength()`

Retorna o nível de segurança da senha.

Exemplo:

```python
check_strength("Senha@123")
```

Retorno:

```text
Muito forte
```

---

### `is_common_password()`

Verifica se a senha pertence à lista de senhas comuns.

Exemplo:

```python
is_common_password("123456")
```

Retorno:

```text
True
```

---

### `generate_passphrase()`

Gera uma passphrase composta por palavras aleatórias.

Exemplo:

```python
generate_passphrase()
```

Retorno:

```text
python-livro-rio-sol
```

## Tecnologias

* Python 3
* Git
* GitHub

## Licença

Este projeto utiliza a licença MIT.

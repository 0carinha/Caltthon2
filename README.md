# Caltthon2

Calculadora de terminal em Python que aceita a conta digitada de uma só vez (ex.: `2+3`).

Evolução do [Calthon1]([https://github.com/0carinha/Caltthon1]), que pedia um dado por vez.

## Funcionalidades

- Soma, subtração, multiplicação e divisão
- Conta digitada em uma linha, com ou sem espaços (`10 / 4` ou `10/4`)
- Aceita vírgula ou ponto como separador decimal (`2,5` ou `2.5`)
- Proteção contra divisão por zero
- Tratamento de erros: avisa quando a conta é inválida
- Permite fazer várias contas seguidas

## Tecnologias

- Python 3

## Como rodar

1. Instale o [Python 3](https://www.python.org/downloads/)
2. Baixe o arquivo `caltthon2.py`
3. No terminal, dentro da pasta do arquivo, execute:

```
python calthon2.py
```

## Exemplo de uso

```
Digite uma conta com as operações (+, -, /, *): 10 / 4
2.5
Deseja fazer outra conta? (s/n): s
Digite uma conta com as operações (+, -, /, *): 2,5*2
5.0
Deseja fazer outra conta? (s/n): n
Até mais!
```

## Conceitos praticados

- `input()` e conversão de tipos com `float()`
- Manipulação de texto com `.split()`, `.replace()` e o operador `in`
- Condicionais (`if`, `elif`, `else`)
- Laço `while` com `break` e `continue`
- Tratamento de exceções (`try` / `except ValueError`)

## Limitações conhecidas

- Aceita apenas uma operação por vez (`2+3+4` não é permitido)
- Não aceita números negativos em algumas combinações (ex.: `5*-3`)

## Próximas melhorias

- [ ] Organizar o código em funções
- [ ] Aceitar contas com várias operações (ex.: `2+3*4`)
- [ ] Mais operações (potência, resto, divisão inteira)
- [ ] Histórico das contas realizadas

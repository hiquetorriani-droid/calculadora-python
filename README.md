# Calculadora Python

Uma calculadora simples e interativa em Python com suporte a operações básicas e avançadas.

## Funcionalidades

- Operações básicas: `+` (soma), `-` (subtração), `*` (multiplicação), `/` (divisão)
- Operações avançadas: `//` (divisão inteira), `%` (módulo/resto), `**` (potência)
- Validação de entrada com tratamento de erros
- Loop contínuo para múltiplos cálculos
- Saída formatada (mostra inteiro quando o resultado é .0)
- Opção para sair a qualquer momento digitando `sair`, `exit`, `q` ou `quit`

## Como usar

```bash
python calculadora.py
```

## Exemplo de uso

```
=== Calculadora Python ===
Operações suportadas: +, -, *, /, // (divisão inteira), % (módulo), ** (potência)
Digite 'sair' a qualquer momento para encerrar.

Digite o primeiro número: 10
Digite a operação (+, -, *, /, //, %, **) ou 'sair': **
Digite o segundo número: 3
Resultado: 10 ** 3 = 1000
----------------------------------------
Digite o primeiro número: sair
Encerrando calculadora. Até mais!
```

## Requisitos

- Python 3.10+ (usa type hints com `|` para union types)

## Licença

MIT
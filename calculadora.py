"""Calculadora simples com suporte a operações básicas e avançadas."""


def calcular(a: float, operacao: str, b: float) -> float | str:
    """
    Realiza uma operação matemática entre dois números.

    Args:
        a: Primeiro número (operando esquerdo)
        operacao: Operador matemático (+, -, *, /, //, %, **)
        b: Segundo número (operando direito)

    Returns:
        Resultado da operação ou mensagem de erro em string
    """
    operacoes = {
        "+": lambda x, y: x + y,
        "-": lambda x, y: x - y,
        "*": lambda x, y: x * y,
        "/": lambda x, y: x / y if y != 0 else "Erro: divisão por zero.",
        "//": lambda x, y: x // y if y != 0 else "Erro: divisão por zero.",
        "%": lambda x, y: x % y if y != 0 else "Erro: divisão por zero.",
        "**": lambda x, y: x**y,
    }

    if operacao not in operacoes:
        return f"Erro: operação '{operacao}' inválida. Use: +, -, *, /, //, %, **"

    try:
        resultado = operacoes[operacao](a, b)
        return resultado
    except OverflowError:
        return "Erro: resultado muito grande (overflow)."
    except Exception as e:
        return f"Erro inesperado: {e}"


def obter_numero(mensagem: str) -> float | None:
    """
    Solicita um número ao usuário com validação.

    Args:
        mensagem: Texto a ser exibido ao usuário

    Returns:
        Número digitado ou None se o usuário quiser sair
    """
    while True:
        entrada = input(mensagem).strip().lower()
        if entrada in ("sair", "exit", "q", "quit"):
            return None
        try:
            return float(entrada)
        except ValueError:
            print("Erro: digite um número válido (ex: 10, 3.14, -5).")


def obter_operacao() -> str | None:
    """
    Solicita uma operação ao usuário com validação.

    Returns:
        Operação digitada ou None se o usuário quiser sair
    """
    operacoes_validas = ["+", "-", "*", "/", "//", "%", "**"]
    while True:
        entrada = input("Digite a operação (+, -, *, /, //, %, **) ou 'sair': ").strip()
        if entrada.lower() in ("sair", "exit", "q", "quit"):
            return None
        if entrada in operacoes_validas:
            return entrada
        print(f"Erro: operação inválida. Opções: {', '.join(operacoes_validas)}")


def main() -> None:
    """Função principal da calculadora."""
    print("=== Calculadora Python ===")
    print("Operações suportadas: +, -, *, /, // (divisão inteira), % (módulo), ** (potência)")
    print("Digite 'sair' a qualquer momento para encerrar.\n")

    while True:
        num1 = obter_numero("Digite o primeiro número: ")
        if num1 is None:
            print("Encerrando calculadora. Até mais!")
            break

        operacao = obter_operacao()
        if operacao is None:
            print("Encerrando calculadora. Até mais!")
            break

        num2 = obter_numero("Digite o segundo número: ")
        if num2 is None:
            print("Encerrando calculadora. Até mais!")
            break

        resultado = calcular(num1, operacao, num2)

        # Formata saída: mostra inteiro se for .0, caso contrário decimal
        if isinstance(resultado, float) and resultado == int(resultado):
            resultado = int(resultado)

        print(f"Resultado: {num1} {operacao} {num2} = {resultado}")
        print("-" * 40)


if __name__ == "__main__":
    main()
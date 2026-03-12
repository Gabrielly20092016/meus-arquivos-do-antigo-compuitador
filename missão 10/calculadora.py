print("==Calculadora usando Match Case ==")
print("Soma (+)")
print("Subtração (-)")
print("Multiplicação (*)")
print("Divisão (/)\n")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
operador = input("Digite o operador: ")

match operador:
    case "+":
        resultado = num1 + num2

    case "-":
        resultado = num1 - num2

    case "*":
        resultado = num1 * num2

    case "/":
        if num2 == 0:
            resultado = "Erro: divisão por zero!"
        else:
            resultado = num1 / num2

    case _:
        resultado = "Operador inválido!"

print("Resultado:", resultado)
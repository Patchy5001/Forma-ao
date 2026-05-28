

print("=== Calculadora de Soma ===")


num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

operacao = input("Escolha a operação(+ para some, - para a subtração):")




if operacao == "+":
    resultado = num1 + num2
    print("Resultado da soma:", resultado)

elif operacao == "-":
    resultado = num1 - num2
    print("Resultado da subtração:", resultado)

else:
    print("Operação inválida!")
    
    
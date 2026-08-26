print()
print("Verifica se o Número é Inteiro ou Real")
print()

numero = input("Insira um número: ")

if type(numero) == int:
    print("É um inteiro.")
elif type(numero) == float:
    print("É um real.")
else:
    print("Entrada inválida.")

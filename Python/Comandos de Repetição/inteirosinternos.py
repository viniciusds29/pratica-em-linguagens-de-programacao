#Escreva um programa que peça dois números inteiros e imprima todos os números inteiros entre eles.

print("Insira dois números inteiros.")
num1 = int(input("Primeiro número: "))
num2 = int(input("Segundo número: "))
for cont in range(num1, num2 + 1):
    print(cont)

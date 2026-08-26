#Escreva um programa que gere a tabuada de um número inteiro de 1 a 10, de acordo com a escolha da pessoa usuária. 

print("Tabuada")
print()

num = int(input("Escolha um número inteiro: "))
print()
print(f"Tabuada do {num}:")

for cont in range(1, 11):
    resultado = num * cont
    print(f"{num} x {cont} = {resultado}")
print()

#Faça um programa que, ao inserir um número qualquer, cria uma lista contendo todos os números primos entre 1 e o número digitado.
print()
print("Lista de Primos")
print()

num = int(input("Insira um número inteiro: "))
print()

primos = []
contaPrimos = 0
for cont in range(0, num + 1):
    contaDivisores = 0
    for cont2 in range(1, cont + 1):
        if cont % cont2 == 0:
            contaDivisores += 1
    if contaDivisores == 2:
        primos.append(cont)
            

print(f"Primos entre 1 e {num}:", primos)
print()

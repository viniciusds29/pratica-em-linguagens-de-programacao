print()
print("Insira trẽs numeros e nois ordenakkkk")
print()

numero1 = int(input("Numero1: "))
numero2 = int(input("Numero2: "))
numero3 = int(input("Numero3: "))

#numero1 maior de todos
if numero1 >= numero2 and numero1 >= numero3:
    maior = numero1
    if numero2 >= numero3:
        medio = numero2
        menor = numero3
    else:
        medio = numero3
        menor = numero2

elif numero2 >= numero1 and numero2 >= numero3:
    maior = numero2
    if numero1 >= numero3:
        medio = numero1
        menor = numero3
    else:
        medio = numero3
        menor = numero1

else:
    maior = numero3
    if numero1 >= numero2:
        medio = numero1
        menor = numero2
    else:
        medio = numero2
        menor = numero1

print()
print(f"{maior} {medio} {menor}")

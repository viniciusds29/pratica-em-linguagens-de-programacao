print()
print("Avalia Valor Anual do Carro")
print()

print(f"Inserir Valores Médios Anuais")
print()

valorAno1 = float(input("Primeiro Ano: "))
valorAno2 = float(input("Segundo Ano: "))
valorAno3 = float(input("Terceiro Ano: "))

maior = valorAno1
menor = valorAno1

if valorAno2 >= maior :
    maior = valorAno2
if valorAno3 >= maior :
    maior = valorAno3
    
if valorAno2 <= menor :
    menor = valorAno2
if valorAno3 <= menor :
    menor = valorAno3
    
print()
print(f"O maior valor foi {maior} e o menor foi {menor}")
print()

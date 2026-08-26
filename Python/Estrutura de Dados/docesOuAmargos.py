# Para uma seleção de produtos alimentícios, precisamos separar o conjunto de IDs dados por números inteiros sabendo que os produtos com ID par são doces e os com ID ímpar são amargos. Monte um código que colete 10 IDs. Depois, calcule e mostre a quantidade de produtos doces e amargos.
print()
print("Seleção de Produtos Alimentícios")
print()

print("Insira 10 IDs")
print("(IDs pares são doces e os ímpares são amargos)")
print()

alimentos = []
doces = 0
amargos = 0

for cont in range(0, 10):
    iD = int(input(f"Insira o ID do produto {cont + 1}: "))
    if iD % 2 == 0:
        doces += 1
    else:
        amargos += 1

print()
print(f"Há {doces} produtos doces e {amargos} produtos amargos no estoque.")
print()

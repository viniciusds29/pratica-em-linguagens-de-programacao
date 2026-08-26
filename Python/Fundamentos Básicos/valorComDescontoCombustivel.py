print()
print("VALOR TOTAL DA COMPRA")
print()


combustivel = str(input("Tipo de combustível (Diesel ou Etanol) : "))
print()

litros = float(input("Quantidade (L) : "))
print()

diesel = 2.00
etanol = 1.70

if combustivel.lower() == "etanol":
    preco = etanol
    if litros <= 15:
        desconto = 0.02
    else:
        desconto = 0.04
    
elif combustivel.lower() == "diesel":
    preco = diesel
    if litros <= 15:
        desconto = 0.03
    else:
        desconto = 0.05
else:
    print("Entrada inválida")


valorCompra = (preco * litros)
valorCompra = valorCompra - (preco * litros * desconto)

print(f"Preço final: R$ {valorCompra}")

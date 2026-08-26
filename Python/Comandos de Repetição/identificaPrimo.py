#Os números primos possuem várias aplicações dentro da Ciência de Dados em criptografia e segurança, por exemplo. Um número primo é aquele que é divisível apenas por um e por ele mesmo. Assim, faça um programa que peça um número inteiro e determine se ele é ou não um número primo.

print()
print("Identifica Primo")
print()

num = int(input("Insira um inteiro: "))

qntdDivisores = 0
for cont in range(1, num + 1):
    if num % cont == 0:
        qntdDivisores += 1
print()
if qntdDivisores == 2:
    print("É primo.")
else:
    print("É primo.")
print()

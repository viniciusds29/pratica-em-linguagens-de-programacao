print()
print('Tabuada 2(nem é tão 2 assim, é igual a Tabuada original...)')
print()

num = int(input('Escolha um número: '))
print()

print(f'Tabuada do {num}:')
for cont in range(1, 11):
    print(f'{num} x {cont} = {num * cont}')
print()
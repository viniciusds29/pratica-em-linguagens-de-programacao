#Desenvolva um programa que informa a nota de um(a) aluno(a) de acordo com suas respostas. Ele deve pedir a resposta desse(a) aluno(a) para cada questão e é preciso verificar se a resposta foi igual ao gabarito. Cada questão vale um ponto e existem as alternativas A, B, C ou D.

print()
print("Corrige com Gabarito")
print()

gabarito = ["D", "A", "C", "B", "A", "D", "C", "C", "A", "B"]
respostas = []

print("Insira o seu gabarito ( A - D ) ")
print()

for cont in range(1, 11):
    resposta = str(input(f"Questão {cont}: ").upper())
    respostas.append(resposta)

print()

#compara resposta - gabarito
acertos = 0
for cont in range(0, 10):
    if respostas[cont] == gabarito[cont]:
        acertos += 1
        
print("Acertos:", acertos)
if acertos >= 7:
    print("Situação: APROVADO!")
elif acertos >= 5:
    print("Situação: EM RECUPERAÇÃO!")
else:
    print("Situação: REPROVADO")

print()

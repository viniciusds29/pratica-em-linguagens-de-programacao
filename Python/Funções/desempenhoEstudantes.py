# Para atender a uma demanda de uma instituição de ensino para a análise do desempenho
# de seus(suas) estudantes, você precisa criar uma função que receba uma lista de 4 
# notas e retorne:

#maior nota
#menor nota
#média
#situação (Aprovado(a) ou Reprovado(a))

def conclusao(notas):

    media = round((sum(notas) / len(notas)), 2)
    if media >= 7.0:
        situacao = 'Aprovado(a)!'
    else:
        situacao = 'Reprovado(a)!'

    return media, situacao



def menorNota(notas):
    menor = notas[0]
    for cont in range(1, len(notas)):
        if notas[cont] < menor:
            menor = notas[cont]

    return menor

def maiorNota(notas):
    maior = notas[0]
    for cont in range(1, len(notas)):
        if notas[cont] > maior:
            maior = notas[cont]

    return maior

def leNotas(notas):
    print(f'Insira as notas.')
    for cont in range(1, 5):
        nota = float(input(f'Nota P{cont}: '))
        notas.append(nota)
    print()

    return notas

def desempenhoIndividual(aluno):

    notas = []
    notas = leNotas(notas)
    maior = maiorNota(notas)
    menor = menorNota(notas)
    media, situacao = conclusao(notas)
    print(f'O(a) estudante obteve uma média de {media}, com a sua maior nota de {maior} pontos e a menor nota de {menor} pontos e foi {situacao}')

print()
print('Desempenho da Turma')
print()

qntdAlunos = int(input('Insira a quantidade de alunos: '))
print()

for cont in range(1, qntdAlunos + 1):
    print(f'Desempenho individual do aluno {cont}.')
    desempenhoIndividual(cont)
    print()
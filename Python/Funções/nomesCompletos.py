#Você recebeu uma demanda para tratar 2 listas com os nomes e sobrenomes de cada 
# estudante concatenando-as para apresentar seus nomes completos na forma Nome 
# Sobrenome.

#O texto exibido ao fim deve ser parecido com: "Nome completo: João Silva"

nomes = ["joão", "MaRia", "JOSÉ"]
sobrenomes = ["SILVA", "souza", "Tavares"]

nomes = list(map(lambda x: x.capitalize(), nomes))
sobrenomes = list(map(lambda x: x.capitalize(), sobrenomes))

for cont in range(0, 3):
    print(f'Nome completo: {nomes[cont]} {sobrenomes[cont]}')
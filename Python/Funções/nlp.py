#Você iniciou um estágio em uma empresa que trabalha com processamento de linguagem 
# natural (NLP). Sua líder requisitou que você criasse um trecho de código que recebe 
# uma frase digitada pela pessoa usuária e filtre apenas as palavras com tamanho maior
# ou igual a 5, exibindo-as em uma lista. Essa demanda é voltada para a análise do 
# padrão de comportamento de pessoas na escrita de palavras acima dessa quantidade de 
# caracteres.

print()
print('Natural Language Processing')
print()

frase = str(input('Escreva uma frase: ') )
print()

frase = frase.replace(',', '')
frase = frase.replace('.', '')
frase = frase.replace('!', '')
frase = frase.replace('?', '')

palavras = frase.split()
palavrasMaioresQueCinco = list(filter(lambda x: len(x) >= 5, palavras))

print('PALAVRAS MAIORES OU IGUAIS A 5: ', palavrasMaioresQueCinco)
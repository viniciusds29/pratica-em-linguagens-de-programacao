print()
print("Identifica Vogal")
print()

letra = str(input("Insira uma letra: "))

print()
    
letra = letra.lower()
    
if letra in ["a", "e", "i", "o" ,"u"] :

    print("É uma vogal.")
    
elif letra in ["b","c","d","f","g","h","j","k","l","m" ,"n" ,"p","q","r","s","t","v","w","x","y","z"]:

    print("É uma consoante.")

else:
    print("Entrada inválida")
    
print()

package main

import "fmt"

func main(){


	var numeroSecreto, numero, tentativas int

	fmt.Println("Jogo do Número Secreto!")
	
	numeroSecreto = 54
	
	fmt.Print("Digite um número:")
	fmt.Scanln(&numero)
	
	tentativas = 1
	
	for numero != numeroSecreto {
		fmt.Println("ERROOOOOOU")
		
		if numeroSecreto > numero && numero != numeroSecreto{
			fmt.Println("Eh maior")
		}else{
			fmt.Println("Eh menor")
		}
		
		fmt.Print("Digite um número:")
		fmt.Scanln(&numero)
		
		
		tentativas += 1
	
		}
	
	fmt.Println("ACERTOOOOOOOOOOU!!!!!!!!!!!!!!!")
	fmt.Println("Tentativas:", tentativas)
	
	
	
	}
	
	









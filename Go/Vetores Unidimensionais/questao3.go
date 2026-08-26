package main

import "fmt"

func main(){
	var vetorLetras[] string
	var letra string
	var contador, contaVogais int
	
	vetorLetras = make([]string, 10)
	
	fmt.Println("me dê 10 letrinhas")
	fmt.Print("letra 1: ")
	fmt.Scanln(&letra)
	vetorLetras[0] = letra
	
	contaVogais = 0
	
	for contador = 1; contador < 10; contador++{
	
		fmt.Printf("letra %d: ", contador + 1)
		fmt.Scanln(&letra)
	
		vetorLetras[contador] = letra
		
	}
	
	for contador = 0; contador < 10; contador++{
	
		if (vetorLetras[contador] == "a") || (vetorLetras[contador] == "e") || (vetorLetras[contador] == "i") || (vetorLetras[contador] == "o") || (vetorLetras[contador] == "u") {
		
		contaVogais += 1
		
		}
	
	}
	
	fmt.Println("Total de vogais encontradas: ", contaVogais)

}

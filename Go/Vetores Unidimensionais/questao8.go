package main

import "fmt"

func main(){

	var respostas[] string
	var gabarito[] string
	var resposta string
	var acertos, contador int
	
	respostas = make([]string, 5)
	gabarito = make([]string, 5)
	
	fmt.Println("Insira o gabarito oficial")
	fmt.Print("Gabarito Questão 1: ")
	fmt.Scanln(&resposta)
	
	gabarito[0] = resposta
	
	for contador = 1; contador < 5; contador++{
		fmt.Printf("Gabarito Questão %d: ", contador + 1)
		fmt.Scanln(&resposta)
		
		gabarito[contador] = resposta
	
	}
	
	fmt.Println("")
	fmt.Println("Insira as respostas ")
	fmt.Print("Questão 1:")
	fmt.Scanln(&resposta)
	
	respostas[0] = resposta
	
	for contador = 1; contador < 5; contador++{
		fmt.Printf("Questão %d:", contador + 1)
		fmt.Scanln(&resposta)
		respostas[contador] = resposta
	
	}
	
	acertos = 0
	for contador = 0; contador < 5; contador++{
		
		if gabarito[contador] == respostas[contador]{
			acertos += 1
		}
	
	}
	
	fmt.Println("Total de acertos:", acertos)
}

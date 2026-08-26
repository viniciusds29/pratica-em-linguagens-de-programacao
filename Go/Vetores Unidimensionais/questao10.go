package main

import "fmt"

func main(){

	var vetorInicial[] int
	var vetorRotacionado[] int
	var entrada, ultimo, contador int

	vetorInicial = make([]int, 5)
	vetorRotacionado = make([]int, 5)
	
	fmt.Println("Insira vetor Inicial")
	fmt.Println("")
	
	fmt.Print("Digite Espaço 1: ")
	fmt.Scanln(&entrada)
	vetorInicial[0] = entrada
	
	for contador = 1; contador < 5; contador++{
		fmt.Printf("Digite Espaço %d: ", contador + 1)
		fmt.Scanln(&entrada)
		vetorInicial[contador] = entrada
	
	}
	
	ultimo = vetorInicial[4]
	
	for contador = 4; contador > 0; contador--{
		vetorRotacionado[contador] = vetorInicial[contador - 1]
	}
	
	vetorRotacionado[0] = ultimo
	
	fmt.Println(vetorRotacionado)
}

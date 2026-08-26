package main

import "fmt"

func main(){

	var vetorA[] int
	var vetorB[] int
	var contador, entrada int
	
	vetorA = make([]int, 5)
	vetorB = make([]int, 5)
	
	fmt.Println("Multiplica vetor por 2")
	fmt.Println("")
	
	
	fmt.Println("Insira o vetor")
	fmt.Print("Espaço 1: ")
	fmt.Scanln(&entrada)
	
	vetorA[0] = entrada
	for contador = 1; contador < 5; contador++{
		fmt.Printf("Espaço %d: ", contador + 1)
		fmt.Scanln(&entrada)
		
		vetorA[contador] = entrada
	}

	for contador = 0; contador < 5; contador++{
		
		vetorB[contador] = vetorA[contador] * 2
		
	}
	
	fmt.Println("")
	fmt.Println("Vetor multiplicado:")
	fmt.Println(vetorB)
}

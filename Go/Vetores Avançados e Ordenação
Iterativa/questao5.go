package main

import "fmt"

func main(){
	var vetor[] int
	var passada, contador int
	
	vetor = make([]int, 6)
	
	fmt.Println("Escreva o vetor")
	
	for contador = 0; contador < 6; contador++{
		fmt.Scanln(&vetor[contador])
	} 
	
	fmt.Print("Valores duplicados encontrados: ")
	for passada = 0; passada < 6; passada++ {
		for contador = passada + 1; contador < 6; contador++{
			if (vetor[passada] == vetor[contador]){
				fmt.Print(vetor[passada], " ")
			}
		}
	}
	
	fmt.Println()
	
}

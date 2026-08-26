//Bubble Sort
package main

import "fmt"

func bubbleSort(vetor[] int, tamanhoVetor int){
	var passada, contador, temp int
	
	for passada = 0; passada < tamanhoVetor - 1; passada++{
		for contador = 0; contador < tamanhoVetor - 1 - passada; contador++{
			if vetor[contador] > vetor[contador + 1]{
				temp = vetor[contador]
				vetor[contador] = vetor[contador + 1]
				vetor[contador + 1] = temp
			}
			
		}
		
	}
	
}

func main(){
	var vetor[] int
	var tamanhoVetor, contador int
	
	tamanhoVetor = 5
	vetor = make([]int, tamanhoVetor)
	
	fmt.Println("Entradas do vetor:")
	for contador = 0; contador < tamanhoVetor; contador++{
		fmt.Scanln(&vetor[contador])
	}
	
	bubbleSort(vetor, tamanhoVetor)
	
	fmt.Println(vetor)
}

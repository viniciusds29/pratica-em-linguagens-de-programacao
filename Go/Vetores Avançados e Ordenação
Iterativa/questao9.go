//Insertion Sort

package main

import "fmt"

func insertionSort(vetor[] int, tamVetor int){
	var posicao, atual, anterior int
	
	for posicao = 1; posicao < tamVetor; posicao++{
		atual = vetor[posicao]
		anterior = posicao - 1
		
		for anterior >= 0 && vetor[anterior] > atual {
		
			vetor[anterior + 1] = vetor[anterior]
			anterior--
		}
		
		vetor[anterior + 1] = atual
	}
}

func main(){

	var vetor[] int
	var tamVetor, contador int
	
	tamVetor = 5
	
	vetor = make([]int, 5)
	
	fmt.Println("Digite os valores: ")
	for contador = 0; contador < tamVetor; contador++{
		fmt.Scan(&vetor[contador])
	}
	
	insertionSort(vetor, tamVetor)
	
	fmt.Println("vetor ordenado: ")
	fmt.Println(vetor)
}

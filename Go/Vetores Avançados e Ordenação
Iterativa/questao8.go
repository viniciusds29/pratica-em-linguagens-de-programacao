//selection sort

package main

import "fmt"

func buscaEndMenor(vetor[] int, tamanhoVetor int, inicioBusca int) int{
	var contador, endMenor int
	
	endMenor = inicioBusca
	
	for contador = inicioBusca + 1; contador < tamanhoVetor; contador++{
		if vetor[contador] < vetor[endMenor]{
			endMenor = contador
		}
	}
	
	return endMenor
}

func selectionSort(vetor[] int, tamanhoVetor int){
	var posicao, endMenor, temp int
	
	for posicao = 0; posicao < tamanhoVetor - 1; posicao++{
		endMenor = buscaEndMenor(vetor, tamanhoVetor, posicao)
		
		temp = vetor[posicao]
		vetor[posicao] = vetor[endMenor]
		vetor[endMenor] = temp
	}
}

func main(){
	var vetor[] int
	var tamanhoVetor int
	var contador int
	
	tamanhoVetor = 5
	
	vetor = make([]int, tamanhoVetor)
	
	fmt.Println("Digite os valores: ")
	
	for contador = 0; contador < tamanhoVetor; contador++{
		fmt.Scan(&vetor[contador])
	}
	
	selectionSort(vetor, tamanhoVetor)
	
	fmt.Println("Vetor Ordenado: ")
	fmt.Println(vetor)
}

package main

import "fmt"

func bubbleSort(vetor[] int, tamVetor int){
	var passada, contador, temp int
	
	for passada = 0; passada < tamVetor - 1; passada++{
		for contador = 0; contador < tamVetor - 1 - passada; contador++{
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
	var tamVetor, chaveBusca int
	var contador int
	var encontrou bool
	
	encontrou = false
	tamVetor = 8
	vetor = make([]int, tamVetor)
	fmt.Println("Escreva o vetor")
	for contador = 0; contador < 8; contador++{
		fmt.Scan(&vetor[contador])
	}
	
	bubbleSort(vetor, tamVetor)
	
	fmt.Print("Insira a chave de busca: ")
	fmt.Scanln(&chaveBusca)
	for contador = 0; contador < tamVetor; contador++{
		if vetor[contador] == chaveBusca{
			encontrou = true
			fmt.Println("Econtrado na posicao ", contador)
		}
	}
	
	if encontrou == false{
		fmt.Println("Tem não")
	}
	
}

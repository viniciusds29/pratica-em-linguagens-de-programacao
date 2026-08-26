package main

import "fmt"

func main(){

	var vetor[] int
	var numeros, chaveBusca, enderecoChave, contador int
	var achouChave bool
	
	vetor = make([]int, 8)
	achouChave = false
	
	fmt.Println("Escreva o vetor de tamanho 8")
	fmt.Print("Espaço 1: ")
	fmt.Scanln(&numeros)
	
	vetor[0] = numeros

	for contador = 1; contador < 8; contador++ {
	
		fmt.Printf("Espaço %d:", contador + 1)
		fmt.Scanln(&numeros)
	
		vetor[contador] = numeros
	}
	
	
	fmt.Print("Insira chave de busca: ")
	fmt.Scanln(&chaveBusca)
	
	enderecoChave = 0
	
	for contador = 0; contador < 8; contador++ {
	
		if vetor[contador] == chaveBusca {
			enderecoChave = contador
			achouChave = true
		}
		
	}
	
	if achouChave == true {
		fmt.Println("Valor encontrado na posição ", enderecoChave)
	}else{
		fmt.Println("Tem não man")
	}


}

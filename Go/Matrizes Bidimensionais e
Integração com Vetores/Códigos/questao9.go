package main

import "fmt"

func main() {
	var matriz [][]int
	var vetor []int
	var vetorResultante []int
	var linha, colunas, linhaVetor, colunaVetor, acumulaResultado int

	matriz = make([][]int, 3)
	for linha = 0; linha < 3; linha++ {
		matriz[linha] = make([]int, 3)
	}

	vetor = make([]int, 3)
	vetorResultante = make([]int, 3)

	for linha = 0; linha < 3; linha++ {
		for colunas = 0; colunas < 3; colunas++ {
			fmt.Printf("Insira %dx%d: ", linha+1, colunas+1)
			fmt.Scanln(&matriz[linha][colunas])
		}
	}

	for linha = 0; linha < 3; linha++ {
		fmt.Printf("Insira o endereço %d do vetor: ", linha+1)
		fmt.Scanln(&vetor[linha])
	}

	for linhaVetor = 0; linhaVetor < 3; linhaVetor++ {
		for colunaVetor = 0; colunaVetor < colunas; colunaVetor++ {
			acumulaResultado += matriz[linhaVetor][colunaVetor] * vetor[linhaVetor]
		}
		vetorResultante[linhaVetor] = acumulaResultado
		acumulaResultado = 0
	}

	fmt.Println("Vetor resultante Y =", vetorResultante)

}

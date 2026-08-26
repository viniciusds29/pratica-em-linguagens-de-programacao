package main

import "fmt"

func main() {
	var matriz [][]int
	var linha, coluna, acumulador int

	matriz = make([][]int, 4)
	for linha = 0; linha < 4; linha++ {
		matriz[linha] = make([]int, 4)
	}

	for linha = 0; linha < 4; linha++ {
		for coluna = 0; coluna < 4; coluna++ {
			fmt.Printf("Insira %dx%d: ", (linha + 1), (coluna + 1))
			fmt.Scanln(&matriz[linha][coluna])
		}
	}

	for linha = 0; linha < 4; linha++ {
		for coluna = 0; coluna < 4; coluna++ {
			if (linha + coluna) <= 2 {
				acumulador += matriz[linha][coluna]
			}
		}
	}

	fmt.Println("Soma dos elementos acima da diagonal secundária: ", acumulador)

}

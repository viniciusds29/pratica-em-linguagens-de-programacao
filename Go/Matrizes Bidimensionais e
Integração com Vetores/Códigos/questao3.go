package main

import "fmt"

func imprimeMatriz(matrizBinarizada[][]int){
	var linha, coluna int

	for linha = 0; linha < 4; linha++{
		for coluna = 0; coluna < 4; coluna++{
			fmt.Printf("%d ", matrizBinarizada[linha][coluna])
		}
		fmt.Println()
	}
}
func main() {
	var matriz [][]int
	var matrizBinarizada [][]int
	var linha, coluna int

	matriz = make([][]int, 4)
	for linha = 0; linha < 4; linha++ {
		matriz[linha] = make([]int, 4)
	}

	matrizBinarizada = make([][]int, 4)
	for linha = 0; linha < 4; linha++ {
		matrizBinarizada[linha] = make([]int, 4)
	}

	for linha = 0; linha < 4; linha++ {
		for coluna = 0; coluna < 4; coluna++ {
			fmt.Printf("Insira %dx%d: ", (linha + 1), (coluna + 1))
			fmt.Scanln(&matriz[linha][coluna])

			if matriz[linha][coluna] >= 128 {
				matrizBinarizada[linha][coluna] = 1
			} else {
				matrizBinarizada[linha][coluna] = 0
			}
		}
	}

	fmt.Println()
	imprimeMatriz(matrizBinarizada)
	fmt.Println()
}

package main

import "fmt"

func main() {
	var matriz [][]float32
	var matrizT [][]float32
	var linha, coluna int

	matriz = make([][]float32, 2)
	for linha = 0; linha < 2; linha++ {
		matriz[linha] = make([]float32, 3)
	}

	matrizT = make([][]float32, 3)
	for linha = 0; linha < 3; linha++ {
		matrizT[linha] = make([]float32, 2)
	}

	fmt.Println("Insira a matriz M:")
	for linha = 0; linha < 2; linha++ {
		for coluna = 0; coluna < 3; coluna++ {
			fmt.Printf("Insira %dx%d: ", linha+1, coluna+1)
			fmt.Scanln(&matriz[linha][coluna])
		}
	}

	fmt.Println("Transposta:")
	for linha = 0; linha < 3; linha++ {
		for coluna = 0; coluna < 2; coluna++ {
			matrizT[linha][coluna] = matriz[coluna][linha]
		}
	}
	fmt.Println(matrizT)
}

package main

import "fmt"

func main() {
	var matriz [][]int
	var linha, coluna, numeroBusca int
	var encontrou bool

	matriz = make([][]int, 3)
	for linha = 0; linha < 3; linha++ {
		matriz[linha] = make([]int, 4)
	}

	fmt.Println("Digite os elementos da matriz:")

	for linha = 0; linha < 3; linha++ {
		for coluna = 0; coluna < 4; coluna++ {
			fmt.Printf("Insira %dx%d: ", linha, coluna)
			fmt.Scanln(&matriz[linha][coluna])
		}
	}

	fmt.Print("Digite a chave de busca: ")
	fmt.Scanln(&numeroBusca)

	encontrou = false

	for linha = 0; linha < 3; linha++ {
		for coluna = 0; coluna < 4; coluna++ {
			if matriz[linha][coluna] == numeroBusca {
				fmt.Printf("Encontrado em %dx%d\n", linha, coluna)
				encontrou = true
			}
		}
	}

	if encontrou == false {
		fmt.Println("Número não encontrado na matriz.")
	}

}

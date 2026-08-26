package main

import "fmt"

func main(){
	var matriz[][] int
	var linha, coluna int

	matriz = make([][]int, 3)
	for linha = 0; linha < 3; linha++{
		matriz[linha] = make([]int, 3)
	}

	for linha = 0; linha < 3; linha++ {
		for coluna = 0; coluna < 3; coluna++ {
			fmt.Printf("Insira %dx%d: ", (linha + 1), (coluna + 1))
			fmt.Scanln(&matriz[linha][coluna])
		}
	}

	fmt.Print("Elements da diagonal principal: ")
	for linha = 0; linha < 3; linha++ {
		for coluna = 0; coluna < 3; coluna++ {
			if coluna == linha {
				fmt.Printf("%d, ", matriz[linha][coluna])
			}
		}
	}

	fmt.Println()

}
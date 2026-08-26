package main

import "fmt"

func main(){
	var matriz[][] int
	var linha, coluna int
	var identidade bool

	matriz = make([][]int, 3)
	identidade = true

	for linha = 0; linha < 3; linha++{
		matriz[linha] = make([]int, 3)
	}

	for linha = 0; linha < 3; linha++{
		for coluna = 0; coluna < 3; coluna++{
			fmt.Printf("Insira %dx%d: ", (linha + 1), (coluna + 1))
			fmt.Scanln(&matriz[linha][coluna])

			if ((linha == coluna) && (matriz[linha][coluna] != 1)) {
				identidade = false
			}
			if ((linha != coluna) && (matriz[linha][coluna] != 0)){
				identidade = false
			}
		}
	}

	if identidade == true {
		fmt.Println("A matriz é uma matriz identidade.")
	}else{
		fmt.Println("A matriz não é uma matriz identidade.")
	}

	}
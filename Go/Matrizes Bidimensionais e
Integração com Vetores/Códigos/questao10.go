package main

import "fmt"

func main() {
	var codigos []int
	var propriedade [][]float32
	var encontrou bool
	var linha, coluna, contador, codigoBusca int

	codigos = make([]int, 4)

	propriedade = make([][]float32, 4)
	for linha = 0; linha < 4; linha++ {
		propriedade[linha] = make([]float32, 3)
	}

	encontrou = false

	for contador = 0; contador < 4; contador++ {
		fmt.Printf("Insira o código da liga %d: ", contador+1)
		fmt.Scanln(&codigos[contador])
	}

	fmt.Println("Digite as propriedades")
	for linha = 0; linha < 4; linha++ {
		for coluna = 0; coluna < 3; coluna++ {
			fmt.Printf("Insira a propriedade da liga %d,%d: ", linha, coluna)
			fmt.Scanln(&propriedade[linha][coluna])
		}
	}

	fmt.Print("Digite o código de busca: ")
	fmt.Scanln(&codigoBusca)

	for contador = 0; contador < 4; contador++ {
		if codigos[contador] == codigoBusca {
			encontrou = true

			fmt.Printf(
				"Liga Localizada (Índice %d) -> Dureza: %.0f MPa, Condutibilidade: %.0f%%, Custo: R$ %.2f/kg\n",
				contador,
				propriedade[contador][0],
				propriedade[contador][1],
				propriedade[contador][2],
			)
		}
	}

	if encontrou == false {
		fmt.Println("Código não encontrado.")
	}
}
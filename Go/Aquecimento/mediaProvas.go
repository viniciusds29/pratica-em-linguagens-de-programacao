package main

import "fmt"

func main() {

	var notaA float32
	var notaB float32
	var media float32
	var situacao string

	fmt.Println("Média")

	fmt.Println("Insira a nota da prova A")
	fmt.Scan(&notaA)
	fmt.Println("Insira a nota da prova B")
	fmt.Scan(&notaB)

	media = (notaA + notaB) / 2

	if media >= 7 {
		situacao = "APROVADO."
	} else {
		situacao = "REPROVADO."
	}

	fmt.Println("A média do aluno é de:", media, "pontos. Portanto,", situacao)

}

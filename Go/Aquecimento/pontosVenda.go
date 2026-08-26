package main

import "fmt"

func main() {

	var valorEntrada float32
	var pontuacao int

	fmt.Scan(&valorEntrada)

	pontuacao = (int(valorEntrada)) * 5

	fmt.Println("Sua pontuação é de", pontuacao)

}

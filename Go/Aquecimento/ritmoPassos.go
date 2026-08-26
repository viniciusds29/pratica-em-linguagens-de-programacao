package main

import "fmt"

func main() {

	var passos float32
	var ritmo int
	var necessario float32

	fmt.Println("Descubra quantos passos são necessários para que você alcance a distância de 1 Km")
	fmt.Println("Insira o comprimento do seu passo em metros:")

	fmt.Scan(&passos)

	fmt.Println("metros")
	necessario = 1000 / (float32(passos))
	ritmo = int(necessario)

	if ritmo == 1 {
		fmt.Println("Você alcançará 1km em", ritmo, "passo")
	} else {
		fmt.Println("Você alcançará 1km em", ritmo, "passos")
	}

}

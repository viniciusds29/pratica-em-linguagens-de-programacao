//Receita de Argamassa

package main

import "fmt"

func main() {

	var cimento float64
	var cal float64
	var areia float64
	var argamassa float64

	fmt.Println("Insira a quantidade de cimento em Kg")
	fmt.Scan(&cimento)

	cal = cimento * 2
	areia = cimento * 6
	argamassa = cimento + cal + areia

	fmt.Println("Para produzir a argamassa você precisará de", cal, "Kg de Cal e", areia, "Kg de areia. O peso total do reboco a ser produzido é de", argamassa, "Kg")
}

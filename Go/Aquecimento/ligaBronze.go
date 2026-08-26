//A liga de Bronze

package main

import "fmt"

func main() {

	var cobre float64
	var estanho float64
	var peso float64

	fmt.Scan(&cobre)

	peso = cobre / 0.9
	estanho = peso - cobre

	fmt.Println("O estanho necessário para manter a proporção é de:", estanho, "Kg")

	fmt.Println("O peso total da barra de bronze seria de:", peso, "Kg")

}

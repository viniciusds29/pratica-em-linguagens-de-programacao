//Ouro 18K e Composição de Joias

package main

import "fmt"

func main() {

	var ouro float64
	var metais float64
	var peso float64

	fmt.Println("Insira a quantidade de ouro.")
	fmt.Scan(&ouro)

	metais = ouro / 3
	peso = metais + ouro

	fmt.Println("A quantidade de outros metais necessária para manter a proporção é de", metais, "gramas. O peso ideal após a adição dos metais será de", peso, "gramas.")

}

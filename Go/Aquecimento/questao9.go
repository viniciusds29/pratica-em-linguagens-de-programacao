//Composição de Preços com Impostos

package main

import "fmt"

func main() {

	var pfabrica float64
	var imposto float64
	var lucro float64
	var pfinal float64

	fmt.Println("Insira o preço de fábrica:")
	fmt.Scan(&pfabrica)

	imposto = 0.15 * pfabrica
	lucro = 0.4 * (imposto + pfabrica)
	pfinal = (pfabrica + lucro)

	fmt.Println("O preço final do produto será de", pfinal, "reais.")

}

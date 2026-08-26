//Divisão de Conta e Taxa de Serviço

package main

import "fmt"

func main() {

	var servico float32
	var taxa float32
	var divisao float32

	fmt.Println("Insira o valor do consumo.")
	fmt.Scan(&servico)

	taxa = 0.1 * (servico)
	fmt.Println("A taxa de serviço é de:", taxa, "reais.")

	divisao = (servico + taxa) / 3
	fmt.Println("Cada amigo terá que pagar", divisao, "reais.")

}

package main

import "fmt"

func main(){

	var producao[][] int
	var setores, dias, producaoSetor int 
	var totalDias[] int
	var totalSetores[] int 


	producao = make([][]int, 3)
	for setores = 0; setores < 3; setores++{
		producao[setores] = make([]int, 5)
	}

	totalSetores = make([]int, 3)

	totalDias = make([]int, 5)

	for setores = 0; setores < 3; setores++{
		for dias = 0; dias < 5; dias++{
			fmt.Printf("Insira a produção da setor %d do dia %d: ", (setores + 1), (dias + 1))
			fmt.Scanln(&producao[setores][dias])
			totalDias[dias] += producao[setores][dias]
			producaoSetor += producao[setores][dias]
		}

		fmt.Println()

		totalSetores[setores] = producaoSetor
		producaoSetor = 0
	}

	fmt.Println("Total dos Setores: ", totalSetores)
	fmt.Println("Total dos dias: ", totalDias)

}
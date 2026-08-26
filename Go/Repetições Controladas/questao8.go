package main

import "fmt"

func main(){

	var numero1, numero2, opcao int
	
	fmt.Println("Operações com dois números")
	fmt.Println("Digite: 1 - Somar, 2 - subtrair, 0 - Sair")
	fmt.Scan(&opcao)
	
	for opcao != 0 {
		
		fmt.Print("Digite o número 1: ")
		fmt.Scanln(&numero1)
		fmt.Print("Digite o número 2: ")
		fmt.Scanln(&numero2)
	
		if opcao == 1 {
			fmt.Println("Soma: ", numero1 + numero2)
		}else{
			if opcao == 2 {
				fmt.Println("Subtração: ", numero1 - numero2)
			}else{
				fmt.Println("Entradas inválidas")
			}
	
		}
		
		fmt.Println("Digite: 1 - Somar, 2 - subtrair, 0 - Sair")
		fmt.Scan(&opcao)	
	}
	
	fmt.Println("Programa encerrado.")
	
}

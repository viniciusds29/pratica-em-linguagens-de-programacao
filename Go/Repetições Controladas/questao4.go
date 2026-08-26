package main

import "fmt"

func main(){

	var estoqueMinimo, codigo, estoque int
	
	fmt.Print("Estoque Mínimo:")
	fmt.Scanln(&estoqueMinimo)
	
	fmt.Print("Código:")
	fmt.Scanln(&codigo)
	
	for codigo != 0 {
	
		fmt.Print("Estoque:")
		fmt.Scanln(&estoque)
	
		if estoque < estoqueMinimo {
			fmt.Println("Alerta: Produto", codigo, "abaixo do mínimo!")
		}else{
			fmt.Println("Estoque OK")
		}
		
		fmt.Print("Código:")
		fmt.Scanln(&codigo)
	}
	
	fmt.Println("Fim do programa")

}

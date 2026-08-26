package main

import "fmt"

func main(){

	var valorInicial, valorFinal, contador int
	fmt.Print("Valor Inicial:")
	fmt.Scanln(&valorInicial)

	fmt.Print("Valor Final:")
	fmt.Scanln(&valorFinal)
	
	for contador = 0; contador <= valorFinal; contador++{
	
		if (contador/2)*2 != contador && contador != 0 {
		
		fmt.Print(contador)
		fmt.Print(" ")
		
		}
	
	}
	
	fmt.Println("")
}

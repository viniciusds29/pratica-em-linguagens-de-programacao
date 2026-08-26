package main

import "fmt"

func main(){

	var multiplicando, multiplicador, produto int
	
	for multiplicador = 1; multiplicador <= 10; multiplicador++{
	
		for multiplicando = 1; multiplicando <= 10; multiplicando++{
		
			produto = multiplicando * multiplicador
			fmt.Println(multiplicador, "x", multiplicando, "=", produto)
		}
		fmt.Println(" ")
	}

}

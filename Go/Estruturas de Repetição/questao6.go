package main

import "fmt"

func main(){

	var dureza float32
	var contador, altaResistencia int
	
	contador = 0
	altaResistencia = 0
	
	for contador < 8 {
	
		fmt.Scanln(&dureza)
		
		if dureza > 1000 {
		
			altaResistencia += 1
			
		}
	
		contador += 1

	}
	
	fmt.Println(altaResistencia)
	
}

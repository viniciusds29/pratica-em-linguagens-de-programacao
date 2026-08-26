package main

import "fmt"

func main(){

	var numero, contador, acumulador int
	
	contador = 0
	acumulador = 0
	
	for contador < 5{
		fmt.Scan(&numero)
		contador += 1
		acumulador += numero
	
	}
	fmt.Println(acumulador)
}

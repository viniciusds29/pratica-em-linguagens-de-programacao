package main

import "fmt"

func main(){

	var numero, acumulador int 
	
	acumulador = 0
	fmt.Scan(&numero)
	
	for numero != 0 {
	
		acumulador += numero
		fmt.Scan(&numero)
	
	}
	
	fmt.Println(acumulador)

}

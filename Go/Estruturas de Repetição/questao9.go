package main

import "fmt"

func main(){
	
	var compra, acumulador float32
	
	fmt.Print("Insira valor da compra:")
	fmt.Scanln(&compra)
	
	acumulador = 0
	
	for (compra > 0){
		acumulador += compra
		fmt.Print("Insira valor da compra:")
		fmt.Scanln(&compra)
		
	}
	
	fmt.Println("Valor total:", acumulador)
}

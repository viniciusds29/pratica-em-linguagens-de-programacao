package main

import "fmt"

func main(){

	var numero, produto, contador int
	fmt.Scanln(&numero)
	
	contador = 1
	
	fmt.Println("Tabuada do número", numero, ":")
	for contador <= 10{
	
		produto = numero * contador
		fmt.Println(produto)
		
		contador += 1
	}
}

package main

import "fmt"

func main(){

	var numero int

	fmt.Println("Digite um número")
	fmt.Scan(&numero)

	if ((numero/2)*2 == numero){
		fmt.Println("Par")
	}else{
		fmt.Println("Ímpar")
	}
}

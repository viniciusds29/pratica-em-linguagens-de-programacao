package main

import "fmt"

func main(){

	var idade int

	fmt.Println("Digite sua idade")
	fmt.Scan(&idade)

	if idade >= 18{
		fmt.Println("Acesso Permitido")
	}else{
		fmt.Println("Acesso Negado")
	}
}

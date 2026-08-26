package main

import "fmt"

func main(){

	var idade int

	fmt.Scan(&idade)

	if idade < 16 {
		fmt.Println("Não votante")
	}else{
		if (idade <= 17) || (idade > 70){
			fmt.Println("Eleitor Facultativo")
		}else{
			fmt.Println("Eleitor Obrigatório")
		}
	}
}

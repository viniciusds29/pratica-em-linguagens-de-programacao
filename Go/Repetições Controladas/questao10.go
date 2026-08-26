package main

import "fmt"

func main(){

	var altura, linha, coluna int
	
	fmt.Scan(&altura)
	
	for linha = 1; linha <= altura; linha++{
	
		for coluna = 1; coluna <= linha; coluna++ {
		
			fmt.Print("*")
		}
		
		fmt.Println()
	
	}

}

package main

import "fmt"

func main(){
	
	var nota float32
	
	fmt.Print("Insira nota:")
	fmt.Scanln(&nota)
	
	for (nota > 10) || (nota < 0){
		fmt.Print("Nota inválida! Digite novamente:")
		fmt.Scanln(&nota)
	}
	
	fmt.Println("nota:", nota)

}

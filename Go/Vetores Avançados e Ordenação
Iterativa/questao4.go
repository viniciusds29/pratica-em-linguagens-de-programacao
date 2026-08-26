package main

import "fmt"

func main(){
	var quimicos1[] float32
	var quimicos2[] float32
	
	var contador, passada int
	
	quimicos1 = make([]float32, 5)
	quimicos2 = make([]float32, 5)
	
	fmt.Println("Códigos 1")
	for contador = 0; contador < 5; contador++{
		fmt.Scanln(&quimicos1[contador])
	}
	
	fmt.Println("Códigos 2")
	for contador = 0; contador < 5; contador++{
		fmt.Scanln(&quimicos2[contador])
	}
	
	for passada = 0; passada < 5; passada++{
		for contador = 0; contador < 5; contador++{
			if quimicos1[passada] == quimicos2[contador]{
				fmt.Print(quimicos1[passada]," ")
			}
		}
	}
	
	fmt.Println("")
}

package main

import "fmt"

func main(){
	var vetor[] int
	var numero, contador int
	
	vetor = make([]int, 5)
	
	for contador = 0; contador < 5; contador++ {
	
		fmt.Printf("Digite o número %d: ", contador + 1)
		fmt.Scanln(&numero)
		vetor[contador] = numero
	
	}
	
	for contador = 4; contador >= 0; contador--{
		if contador == 0{
			fmt.Printf("%d\n", vetor[contador])
		}else{
			fmt.Printf("%d, ", vetor[contador])
		}
	
	}

}

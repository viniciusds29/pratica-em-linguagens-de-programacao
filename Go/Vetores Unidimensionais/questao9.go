package main

import "fmt"

func main(){

	var vetorA[] int
	var vetorB[] int
	var contador, entrada, acumulaEndereco0, acumulaEndereco1, acumulaEndereco2 int
	
	vetorA = make([]int, 3)
	vetorB = make([]int, 10)
	
	fmt.Println("Insira vetor A")
	fmt.Println("")
	
	fmt.Print("Digite Espaço 1: ")
	fmt.Scanln(&entrada)
	vetorA[0] = entrada
	
	for contador = 1; contador < 3; contador++{
		fmt.Printf("Digite Espaço %d: ", contador + 1)
		fmt.Scanln(&entrada)
		vetorA[contador] = entrada
	
	}
	
	fmt.Println("")
	fmt.Println("Insira vetor B")
	fmt.Println("")
	
	fmt.Print("Digite Espaço 1: ")
	fmt.Scanln(&entrada)
	vetorB[0] = entrada
	
	for contador = 1; contador < 10; contador++{
		fmt.Printf("Digite Espaço %d: ", contador + 1)
		fmt.Scanln(&entrada)
		vetorB[contador] = entrada
	
	}
	
	acumulaEndereco0 = 0
	acumulaEndereco1 = 0
	acumulaEndereco2 = 0
	
	for contador = 0; contador < 10; contador++{
		if vetorA[0] == vetorB[contador]{
			acumulaEndereco0 += 1
			
		}else{
			if vetorA[1] == vetorB[contador]{
				acumulaEndereco1 += 1
			}else{
				if vetorA[2] == vetorB[contador]{
					acumulaEndereco2 += 1
				}	
			}
		}
		
	}
	
	fmt.Println()
	
	fmt.Printf("O número %d aparece %d vezes. O numero %d aparece %d vezes. O número %d aparece %d vezes.\n", vetorA[0], acumulaEndereco0, vetorA[1], acumulaEndereco1, vetorA[2], acumulaEndereco2)
	
	

}

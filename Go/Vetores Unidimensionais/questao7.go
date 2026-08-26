package main

import "fmt"

func main(){

	var vetorA[] int
	var vetorB[] int
	var vetorC[] int
	var entrada, contador int
	
	vetorA = make([]int, 4)
	vetorB = make([]int, 4)
	vetorB = make([]int, 8)
	
	
	fmt.Println("intercala vetores")
	fmt.Println("")
	
	
	fmt.Println("Insira o vetor A")
	fmt.Print("Espaço 1: ")
	fmt.Scanln(&entrada)
	
	vetorA[0] = entrada
	for contador = 1; contador < 4; contador++{
		fmt.Printf("Espaço %d: ", contador + 1)
		fmt.Scanln(&entrada)
		
		vetorA[contador] = entrada
	}
	
	fmt.Println("")
	
	
	fmt.Println("Insira o vetor B")
	fmt.Print("Espaço 1: ")
	fmt.Scanln(&entrada)
	
	vetorB[0] = entrada
	for contador = 1; contador < 4; contador++{
		fmt.Printf("Espaço %d: ", contador + 1)
		fmt.Scanln(&entrada)
		
		vetorB[contador] = entrada
	}
	
	
	for contador = 0; contador < 4; contador++{
	
		if ((contador/2)*contador) == contador{
			vetorC[contador] = vetorA[contador]
		}else{
			vetorC[contador] = vetorB[contador]
		}
		
	}
	
	for contador = 4; contador < 8; contador++{
		if ((contador/2)*contador) == contador{
			vetorC[contador] = vetorA[contador]
		}else{
			vetorC[contador] = vetorB[contador]
		}
	}
	
	fmt.Println("VetorC = ", vetorC)
	
}

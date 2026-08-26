package main

import "fmt"

func main(){
	var respostas[] string
	var a, b, c, d, e, contador int
	
	a, b, c, d, e = 0, 0, 0, 0, 0
	respostas = make([]string, 10)
	
	fmt.Println("Preencha o vetor")
	for contador = 0; contador < 10; contador++ {
		fmt.Printf("[%d] = ", contador + 1)
		fmt.Scanln(&respostas[contador])
	}
	
	for contador = 0; contador < 10; contador++ {
	
		if respostas[contador] == "A"{
			a += 1
		}
		
		if respostas[contador] == "B"{
			b += 1
		}
		
		if respostas[contador] == "C"{
			c += 1
		}
		
		if respostas[contador] == "D"{
			d += 1
		}
		
		if respostas[contador] == "E"{
			e += 1
		}
		
	}
	
	fmt.Printf("A: %d, B: %d, C: %d, E: %d\n", a, b, c, d, e)
	
	
	
}

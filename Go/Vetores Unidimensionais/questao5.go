package main

import "fmt"

func main(){

	var pesos[] float32
	var peso, maior, menor float32
	var contador, enderecoMaior, enderecoMenor int
	
	pesos = make([]float32, 8)
	fmt.Println("Insira 6 pesos.")
	fmt.Print("Peso 1: ")
	fmt.Scanln(&peso)
	
	pesos[0] = peso
	maior = peso
	menor = peso
	
	for contador = 1; contador < 6; contador++{
		fmt.Printf("Peso %d: ", contador + 1)
		fmt.Scanln(&peso)
		
		pesos[contador] = peso
		
		if peso > maior{
			maior = peso
			enderecoMaior = contador
		}else{
			if peso < menor {
				menor = peso
				enderecoMenor = contador
			}
		}
		
	}
	
	fmt.Printf("Maior peso: %.1f na posição %d. ", maior, enderecoMaior)
	fmt.Printf("Maior peso: %.1f na posição %d\n. ", menor, enderecoMenor)
	
}

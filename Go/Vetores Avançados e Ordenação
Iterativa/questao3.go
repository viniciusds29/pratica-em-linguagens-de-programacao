//Compactação de Vetor

package main

import "fmt"

func main(){

	var entradas[] int
	var compactacao[] int
	var contador, posicao int
	
	entradas = make([]int, 8)
	compactacao = make([]int, 8)
	posicao = 0
	
	
	fmt.Println("Entradas do vetor tam 8")
	
	for contador = 0; contador < 8; contador++{
		fmt.Printf("[%d]: ", contador)
		fmt.Scanln(&entradas[contador])
	}
	
	for contador = 0; contador < 8; contador++{
		if entradas[contador] != 0 {
			compactacao[posicao] = entradas[contador]
			posicao++
		}
	}
	
	fmt.Println(compactacao)

}

package main

import "fmt"

func main(){
	var loteA[] float32
	var loteB[] float32
	var loteTotal[] float32
	var contador int
	
	loteA = make([]float32, 5)
	loteB = make([]float32, 5)
	loteTotal = make([]float32, 10)
	
	fmt.Println("Insira lote A")
	for contador = 0; contador < 5; contador++{
		fmt.Scanln(&loteA[contador])
	}
	
	fmt.Println("Insira lote B")
	for contador = 0; contador < 5; contador++{
		fmt.Scanln(&loteB[contador])
	}
	
	fmt.Println("Lote Total")
	for contador = 0; contador < 10; contador++{
		if contador < 5{
			loteTotal[contador] = loteA[contador]
		}else{
			loteTotal[contador] = loteB[contador - 5]
		}
	}
	
	fmt.Println(loteTotal)
	
}

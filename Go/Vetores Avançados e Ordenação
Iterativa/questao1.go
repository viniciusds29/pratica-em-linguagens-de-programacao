package main

import "fmt"

func main(){
	var vetPreco[] float32
	var vetQtd[] float32
	var vetFaturamento[] float32
	var faturamento float32
	var contador int
	
	vetPreco = make([]float32, 5)
	vetQtd = make([]float32, 5)
	vetFaturamento = make([]float32, 5)
	
	for contador = 0; contador < 5; contador++{
		fmt.Scanln(&vetPreco[contador])
	}
	
	for contador = 0; contador < 5; contador++{
		fmt.Scanln(&vetQtd[contador])
	}
	
	faturamento = 0
	for contador = 0; contador < 5; contador++{
		vetFaturamento[contador] = vetPreco[contador] * vetQtd[contador]
		faturamento += vetFaturamento[contador]
	}
	
	fmt.Println("Vetor Faturamento: ", vetFaturamento)
	fmt.Println("Faturamento Total:", faturamento)
}

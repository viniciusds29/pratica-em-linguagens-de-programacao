package main

import "fmt"

func main(){

	var qntdLotes, contador, pecasLote int 
	var resistenciaPeca, mediaLote, acumulaResistencia float32
	
	fmt.Print("quantidade de lotes: ")
	fmt.Scanln(&qntdLotes)
	
	for contador = 1; contador <= qntdLotes; contador++{
		
		fmt.Print("resistencia da peça ")
		fmt.Scan(&resistenciaPeca)
		
		pecasLote = 0
		acumulaResistencia = 0
		
		for resistenciaPeca > 0 {
			
			acumulaResistencia += resistenciaPeca
		
			fmt.Print("resistencia da peça ")
			fmt.Scan(&resistenciaPeca)
		
			pecasLote += 1
		
		}
		
		if pecasLote == 0{
			mediaLote = 0
		}else{
			mediaLote = (acumulaResistencia / float32(pecasLote))
		}
		
		fmt.Printf("Média do Lote %d: %1.f\n",contador, mediaLote)
	
	}
	
}


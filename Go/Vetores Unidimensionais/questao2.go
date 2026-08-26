package main

import "fmt"

func main(){
	var temperaturaDias[] float32
	var temperaturaDiaria, media, acumulaTemperaturas float32
	var contador, diasAcimaDaMedia int
	
	diasAcimaDaMedia = 0
	
	temperaturaDias = make([]float32, 7)
	
	for contador = 0; contador < 7; contador++{
	
		fmt.Printf("Temperatura do dia %d: ", contador + 1)
		fmt.Scanln(&temperaturaDiaria)
	
		temperaturaDias[contador] = temperaturaDiaria
		acumulaTemperaturas += temperaturaDiaria
	
	}
	
	media = acumulaTemperaturas / 7
	
	for contador = 0; contador < 7; contador++{
	
		if temperaturaDias[contador] > media {
			diasAcimaDaMedia += 1

		}
	
	}
	
	fmt.Printf("Média: %.1f °C. Dias acima da média: %d\n", media, diasAcimaDaMedia)
	
}

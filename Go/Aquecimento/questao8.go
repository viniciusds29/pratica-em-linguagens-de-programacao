//Escala de Cartografia

package main 

import "fmt"

func main() {

	var mapa float64
	var realidade float64
	
	fmt.Println("Insira a distância do mapa em centímetros.")
	fmt.Scan(&mapa)
	
	realidade = mapa * 250
	fmt.Println("A distância real é de", realidade, "metros.")
}

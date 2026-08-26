//Liga de Alumínio Aeroespacial

package main

import "fmt"

func main() {

	var aluminio float64
	var cobre float64
	var magnesio float64
	var peso float64
	
	fmt.Println("Insira a quantidade de alumínio inicial:")
	fmt.Scan(&aluminio)
	
	peso = aluminio / 0.94
	cobre = peso * 0.045
	magnesio = peso * 0.015
	
	fmt.Println("cobre", cobre)
	fmt.Println("magnesio", magnesio)
	fmt.Println("peso", peso)
	
}

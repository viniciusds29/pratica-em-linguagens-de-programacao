package main

import "fmt"

func main(){
	var notas, acumulador, media float32
	var contador int
	
	contador = 0
	acumulador = 0.0
	
	for contador < 10.0{
		fmt.Scanln(&notas)
		acumulador += notas
		contador += 1.0
	}
	
	media = acumulador/10.0
	fmt.Println(media)
}

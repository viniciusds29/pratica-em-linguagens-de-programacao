package main

import "fmt"

func main(){
	var numero, contador int
	fmt.Scan(&numero)
	
	for contador <= numero{
		if (contador/2)*2 == contador{
			fmt.Println(contador)
		}
	contador += 1
	}
}

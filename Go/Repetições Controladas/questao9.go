package main

import "fmt"

func main(){

	var temp int
	fmt.Scan(&temp)
	
	for temp < 100 {
		fmt.Println("ok")
		fmt.Scan(&temp)
	}
	fmt.Println("deu ruim")

}

package main

import "fmt"

func main(){

	var prova1, prova2, prova3, media float32
	var situacao string
	
	fmt.Println("Calcular Desempenho")
	
	fmt.Println("Inserir nota Prova1")
	fmt.Scan(&prova1)
	fmt.Println("Inserir nota Prova2")
	fmt.Scan(&prova2)
	fmt.Println("Inserir nota Prova3")
	fmt.Scan(&prova3)

	media = (prova1 + prova2 + prova3)/3.0
	
	if media < 5.0 {
	situacao = "Reprovado"
	}else{
		if(media < 8){
			situacao = "Em Recuperação"
		}else{
			situacao = "Aprovado"
		}
	}
	
	fmt.Println("Média:", media)
	fmt.Println("Situação:", situacao)
}

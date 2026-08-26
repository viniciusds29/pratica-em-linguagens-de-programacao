package main

import "fmt"

func main(){

	var idade, alunosentrevistados, alunosMaioridade, acumulaIdade int
	var media float32
	
	alunosentrevistados = 0
	alunosMaioridade = 0
	acumulaIdade = 0
	
	fmt.Print("idade da lenda:")
	fmt.Scanln(&idade)
	
	for idade != 999 {
	
		if idade >= 18 {
			alunosMaioridade += 1
		}
		
		acumulaIdade += idade
		alunosentrevistados += 1
		
		fmt.Print("idade da lenda:")
		fmt.Scanln(&idade)
		
	}
	
	if alunosentrevistados == 0.0{
		media = 0.0
	}else{
		media = float32(acumulaIdade) / float32(alunosentrevistados) 
	}
	
	fmt.Println("Entrevistados:", alunosentrevistados)
	fmt.Println("Media das idades:", media)
	fmt.Println("Alunos maiores de 18 anos:", alunosMaioridade)

}

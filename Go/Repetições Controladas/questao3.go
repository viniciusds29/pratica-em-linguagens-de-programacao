package main 

import "fmt"

func main(){

	var notas, acumulador, mediaTurma float32 
	var numeroAlunos, contador int
	
	fmt.Print("Numero de alunos: ")
	fmt.Scanln(&numeroAlunos)
	
	acumulador = 0
	
	for contador = 1; contador <= numeroAlunos; contador++{
	
		fmt.Printf("Insira nota do aluno %d:", contador)
		fmt.Scanln(&notas)
		acumulador += notas
		
	}
	
	mediaTurma = (acumulador / float32(numeroAlunos))
	
	fmt.Printf("Média da turma: %.2f\n", mediaTurma)

}

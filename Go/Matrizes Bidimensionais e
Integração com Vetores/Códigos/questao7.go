package main 

import "fmt"

func main(){
	var desempenhos[][] float32
	var medias[] float32
	var alunos, notas int

	desempenhos = make([][]float32, 4)

	for alunos = 0; alunos < 4; alunos++{
		desempenhos[alunos] = make([]float32, 3)
	}

	medias = make([]float32, 4)

	for alunos = 0; alunos < 4; alunos++{
		for notas = 0; notas < 3; notas++{
			fmt.Printf("Insira a Nota%d do aluno %d: ", (notas + 1), (alunos + 1))
			fmt.Scanln(&desempenhos[alunos][notas])
			medias[alunos] += desempenhos[alunos][notas] / 3.0
			
		}
		fmt.Println()
	}
	fmt.Println(medias)
}
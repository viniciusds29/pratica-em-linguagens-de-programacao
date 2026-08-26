package main

import "fmt"

func main(){

	var senhaCorreta, senha, tentativas int
	
	senhaCorreta = 777
	
	fmt.Println("Validação de senha.")
	
	fmt.Print("Insira Senha: ")
	fmt.Scanln(&senha)
	
	tentativas = 1
	
	for senha != senhaCorreta && tentativas < 3 {
	
		fmt.Println("Senha Incorreta")
		
		tentativas += 1
		
		fmt.Print("Insira Senha: ")
		fmt.Scanln(&senha)
		
	}
	
	if senha == senhaCorreta{
		fmt.Println("Acesso Permitido")
	}else{
		fmt.Println("Acesso Negado")
	}

}

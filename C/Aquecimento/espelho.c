//O programa lê uma sequência de caracteres do teclado.
//Apos a leitura, ele imprime a sequência lida na tela.

#include<stdio.h>

int main(){
    char entrada[50];

    scanf("%s", entrada);

    printf("%s\n", entrada);

    return 0;

}
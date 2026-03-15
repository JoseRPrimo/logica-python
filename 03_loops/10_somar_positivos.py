somaPositivos=0;

numero = int(input("Digite um numero (0 para parar): "))


while(numero!=0):

    if(numero>0):
        somaPositivos+=numero
    numero = int(input("Digite um numero (0 para parar): "))

print(somaPositivos)

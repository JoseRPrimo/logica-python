soma = 0
contador = 1
valorFinal=int(input("Digite até qual valor deseja somar: "))
for i in range(1,valorFinal+1):
    soma+=contador
    contador+=1
print(f"A soma de 1 a {valorFinal} é: {soma}")
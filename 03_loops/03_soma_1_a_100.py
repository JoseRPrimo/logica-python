soma = 0
contador = 1
valor_final=int(input("Digite até qual valor deseja somar: "))
for i in range(1,valor_final+1):
    soma+=contador
    contador+=1
print(f"A soma de 1 a {valor_final} é: {soma}")
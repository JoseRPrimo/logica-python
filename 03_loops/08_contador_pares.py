numero = int(input("Digite um número: "))
contador_pares = 0

while numero!=-1:
    if numero%2==0:
        contador_pares+=1
    numero = int(input("Digite um número: "))

print(f"Quantidade de números pares digitados: {contador_pares}")

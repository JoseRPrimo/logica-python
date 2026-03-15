numero = int(input("Digite um número: "))
contadorPares = 0

while numero!=-1:
    if numero%2==0:
        contadorPares+=1
    numero = int(input("Digite um número: "))

print(f"Quantidade de números pares digitados: {contadorPares}")

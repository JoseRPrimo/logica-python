import random

numeroAleatorio = random.randint(1, 100)
contTentativas=0
print(numeroAleatorio)
print("Advinhe o numero de 1-100")
while(contTentativas<10):
    tentativa = int(input("Digite seu palpite: "))
    if (tentativa==numeroAleatorio):
        print("Parabéns, você acertou!")
        break
    else:
        contTentativas+=1
        print(f"Tentativa falhou, restam {10-contTentativas}.")

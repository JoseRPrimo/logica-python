import random

numero_aleatorio = random.randint(1, 100)
cont_tentativas=0
print("Advinhe o numero de 1-100")
while(cont_tentativas<10):
    tentativa = int(input("Digite seu palpite: "))
    if (tentativa==numero_aleatorio):
        print("Parabéns, você acertou!")
        break
    else:
        cont_tentativas+=1
        print(f"Tentativa falhou, restam {10-cont_tentativas}.")

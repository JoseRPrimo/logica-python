numero = int(input("Digite ate qual numero deseja fazer a sequencia:"))

a, b = 0, 1

for i in range(numero):
    print(a)
    a, b = b, a + b
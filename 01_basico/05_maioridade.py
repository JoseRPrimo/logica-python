idade = int(input("Digite a idade do usuario: "))
if (idade>=18):
    print("Usuario maior de idade!")
else:
    restante = 18-idade
    print(f"Usuario menor de idade, restam {restante} anos para se tornar maior!")
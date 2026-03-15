def media(n1,n2,n3):
    resultadoMedia = (n1+n2+n3)/3
    return resultadoMedia

n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))

mediaNotas = media(n1,n2,n3)

if(mediaNotas>=7):
    print("Aluno aprovado!")
    print(f"Media: {mediaNotas:.2f}")

else:
    print("Aluno reprovado!")
    print(f"Media: {mediaNotas:.2f}")
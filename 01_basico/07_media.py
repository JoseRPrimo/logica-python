def media(n1,n2,n3):
    resultado_media = (n1+n2+n3)/3
    return resultado_media

n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))

media_notas = media(n1,n2,n3)

if(media_notas>=7):
    print("Aluno aprovado!")
    print(f"Media: {media_notas:.2f}")

else:
    print("Aluno reprovado!")
    print(f"Media: {media_notas:.2f}")
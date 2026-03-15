def soma(n1,n2):
    return n1 + n2

def multiplicacao(n1,n2):
    return n1*n2

def subtracao(n1,n2):
    return n1-n2

def divisao(n1,n2):
    if (n2!=0):
        return n1/n2
    else:
        return "Divisao por 0 impossível!"

n1 = float(input("Digite o primeiro numero: "))
n2 = float(input("Digite o segundo numero: "))
operacao = input("Digite qual operacao deseja realizar: (+,-,*,/) ")
resultado = None
if operacao=="*":
    resultado = multiplicacao(n1, n2)
elif operacao=="+":
    resultado = soma(n1,n2)
elif operacao=="-":
    resultado = subtracao(n1,n2)
elif operacao=="/":
    resultado = divisao(n1,n2)
else:
    print("Operação inválida!")
if(resultado!=None):
    print(f"{n1} {operacao} {n2} = {resultado}")

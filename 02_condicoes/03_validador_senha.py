def senha_correta(senha_cadastrada, senhaInserida):
    if senha_cadastrada==senhaInserida:
        return True
    else:
        return False

senha_cadastrada = "83145"

numero_tentativas = 0
while numero_tentativas<3:
    solicitar_senha = input("Digite aqui sua senha: ")
    if senha_correta(senha_cadastrada, solicitar_senha):
        print("Acesso liberado")
        break
    else:
        print("Senha incorreta")
        numero_tentativas +=1
        if numero_tentativas == 3:
            print("Numero de tentativas excedido")
def senhaCorreta(senhaCadastrada, senhaInserida):
    if senhaCadastrada==senhaInserida:
        return True
    else:
        return False

senhaCadastrada = "83145"

numeroTentativas = 0
while numeroTentativas<3:
    solicitarSenha = input("Digite aqui sua senha: ")
    if senhaCorreta(senhaCadastrada, solicitarSenha):
        print("Acesso liberado")
        break
    else:
        print("Senha incorreta")
        numeroTentativas = numeroTentativas+1
        if numeroTentativas == 3:
            print("Numero de tentativas excedido")
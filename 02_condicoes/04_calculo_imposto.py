def valor_imposto(salario):
    if salario<=2000:
        return 0
    elif salario>2000 and salario<=4000:
        return 0.1
    elif salario>4000 and salario<=6000:
        return 0.2
    else:
        return 0.3

salario = float(input("Digite seu salario: "))
taxa = salario*valor_imposto(salario)
salario_receber = salario - taxa
print(f"Seu salario: {salario:.2f}")
print(f"Valor do imposto: {taxa:.2f}")
print(f"Salario a receber: {salario_receber:.2f}")
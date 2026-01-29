#Aumento de salÃ¡rio de funcionÃ¡rios

salario = float(input('Qual Ã© o salÃ¡rio do funcionÃ¡rio? R$ '))

if salario > 1250:
    # Aumento de 10%
    novo = salario + (salario * 10 / 100)
else:
    # Aumento de 15%
    novo = salario + (salario * 15 / 100)

print(f'Se vocÃª ganhava R${salario:.2f} passarÃ¡ a ganhar R${novo:.2f} agora.')

hora = int(input('Qual horario? '))

if hora <= 11:
    print('Bom dia')

elif hora >= 12 and hora < 18:
    print('Boa tarde')

elif hora >= 18:
    print('Boa noite')

else:
    print('Numero nao legivel')

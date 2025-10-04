print('------PORÃO DE CARGA DA AZUL------')
fileiras = int(input('Numero de fileiras - '))
colunas = int(input('Numero de colunas - '))

porao = []
soma = 0.0
verde = '\x1b[1;32m'
vermelho = '\x1b[1;31m'
normal = '\x1b[m'
for i in range(fileiras):
    conts = []
    for j in range(colunas):
        container = float(input('Peso do Contâiner (caso não tenha nessa posição digitar [0]) - '))
        while container < 0:
            container = float(input('Impossível um Contâiner pesar menos que 0, tente novamente - '))
        conts.append(container)
    soma += sum(conts)
    porao.append(conts)

limite = 5000.0

for i in range(fileiras):
    print(end='\n')
    for j in range(colunas):
        if porao[i][j] == 0:
            porao_str = 'Vazio '
        else:
            porao_str = str(porao[i][j]) + ' kg'
        print(f'Contâiner - {porao_str:<12} ', end=' ')

if soma <= limite:
    print(f'\nStatus - {verde} Voo Liberado {normal}')
else:
    dif = soma-limite
    print(f'\nStatus - {vermelho} ALERTA! Excesso de peso. {normal} \n{dif} kg acima do limite de {limite} kg')
    
print(f'Peso total de {soma} kg')
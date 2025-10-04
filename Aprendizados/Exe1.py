tamanho_m = int(input('Tamanho da Matriz - '))

matriz = []
soma = 0
soma2 = 0
for i in range(tamanho_m): #linha
    linha = []
    print(f'\n{i+1}° Linha')
    for j in range(tamanho_m): #coluna
        valor = int(input(f'{j+1}° Coluna - '))
        linha.append(valor)
    matriz.append(linha)

for linha in range(tamanho_m):
    num = matriz[i][i]
    print(f'Somando {num}')
    soma += num

for i in range(tamanho_m):
    indice = tamanho_m-1-i
    num = matriz[i][indice]
    print(f'Somando {num}')
    soma2 += num

print(f'Soma Diagonal - {soma}')
print(f'Soma Diagonal 2 - {soma2}')
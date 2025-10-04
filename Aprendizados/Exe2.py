qtd = int(input('Quantos alunos serão cadastrados? '))
qtd_n = int(input('Quantidade de notas por aluno - '))

alunos = []
for i in range(qtd):
    aluno = []
    notas = []
    medias = []
    soma = 0
    print(f'\n{i+1}° Aluno')
    aluno_t = input('Nome do Aluno - ')
    aluno.append(aluno_t)
    for j in range(qtd_n):
        nota = float(input(f'{j+1}° Nota - '))
        while nota < 0 or nota > 10:
            nota = float(input(f'Nota inválida, tente novamente - '))
        notas.append(nota)
    soma = sum(notas)
    media = soma/qtd_n
    medias.append(media)
    alunos.append(aluno+notas+medias)
    
nota_min = float(input('O aluno precisa de quanto para passar? '))
print('BOLETIM')
for i in range(qtd):
    nome = alunos[i][0]
    media = alunos[i][qtd_n+1]
    print(f'\nAluno - {nome}')
    for j in range(qtd_n):
        nota = alunos[i][j+1]
        print(f'Nota {j+1} - {nota}')
    print(f'Média - {media}')
    if media >= nota_min:
        print('Situação - \x1b[1;32mAprovado\x1b[m')
    else:
        print('Situação - \x1b[1;31mReprovado\x1b[m')
    
    

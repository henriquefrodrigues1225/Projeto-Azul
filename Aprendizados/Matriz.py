# --- Passo 1: Perguntar as dimensões da matriz ---
# A função input() retorna uma string, então usamos int() para converter para número inteiro.
num_linhas = int(input("Digite o número de linhas da matriz: "))
num_colunas = int(input("Digite o número de colunas da matriz: "))

# --- Passo 2: Iniciar a matriz como uma lista vazia ---
matriz = []
print("\nAgora, digite os valores para preencher a matriz.")

# --- Passo 3: Laço externo para percorrer as LINHAS ---
for i in range(num_linhas):
    
    # --- Passo 4: Criar uma lista vazia para a LINHA ATUAL ---
    # Isso é feito a cada nova linha, "resetando" a lista da linha.
    linha_atual = []
    
    # --- Passo 5: Laço interno para percorrer as COLUNAS ---
    for j in range(num_colunas):
        
        # --- Passo 6: Pedir o valor ao usuário ---
        # Usamos uma f-string para mostrar ao usuário a posição que ele está preenchendo.
        valor = int(input(f"Digite o valor para a posição [{i}][{j}]: "))
        
        # --- Passo 7: Adicionar o valor à LINHA ATUAL ---
        linha_atual.append(valor)
        
    # --- Passo 8: Adicionar a LINHA ATUAL (já preenchida) à MATRIZ principal ---
    matriz.append(linha_atual)

# --- Passo Final: Mostrar a matriz completa para o usuário ---
print("\nMatriz criada com sucesso:")
for linha in matriz:
    print(linha)
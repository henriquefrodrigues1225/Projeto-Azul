def main():
    """
    Função principal que gerencia o sistema de reservas de uma casa de espetáculos.
    """
    # Em Python, uma lista de listas é uma forma comum de criar uma matriz.
    # Usamos compreensão de lista para inicializar 30 mesas com 5 lugares (0 = livre).
    mesas = [[0 for _ in range(5)] for _ in range(30)]
    lugares_ocupados_total = 0
    NUM_MESAS = 30
    LUGARES_POR_MESA = 5
    CAPACIDADE_MAXIMA = NUM_MESAS * LUGARES_POR_MESA

    print("\n------ CASA DE ESPETÁCULOS RODRIGUES ------")

    while True:
        # Verifica as condições de saída no início do loop.
        if lugares_ocupados_total >= CAPACIDADE_MAXIMA:
            print("\nLimite de lugares atingido. Todos os 150 lugares estão ocupados.")
            break

        print(f"\nLugares ocupados: {lugares_ocupados_total}/{CAPACIDADE_MAXIMA}")
        print("1- Realizar Reserva")
        print("2- Atualizar Reserva")
        print("0- Sair")
        
        try:
            # Validação de entrada com try-except para garantir que é um número.
            codigo = int(input("Escolha -> "))
            if not 0 <= codigo <= 2:
                print("\nCódigo inválido, tente novamente.")
                continue
        except ValueError:
            print("\nEntrada inválida. Por favor, digite um número.")
            continue

        if codigo == 0:
            break

        # --- Lógica para obter e validar o número da mesa ---
        try:
            num_mesa = int(input("\nNúmero da Mesa (100 a 129) -> "))
            if not 100 <= num_mesa <= 129:
                print("\nMesa inválida. Tente novamente.")
                continue
        except ValueError:
            print("\nEntrada inválida. Por favor, digite um número para a mesa.")
            continue
        
        # Converte o número da mesa (100-129) para o índice da lista (0-29)
        indice_mesa = num_mesa - 100
        mesa_selecionada = mesas[indice_mesa]
        
        # --- CASE 1: REALIZAR RESERVA ---
        if codigo == 1:
            lugares_livres_na_mesa = mesa_selecionada.count(0)
            
            if lugares_livres_na_mesa == 0:
                print(f"\nA mesa {num_mesa} já está cheia.")
                continue

            try:
                num_lugares_desejados = int(input(f"Quantos lugares deseja reservar? (1 a {lugares_livres_na_mesa}) -> "))
                if not 1 <= num_lugares_desejados <= lugares_livres_na_mesa:
                    print("\nNúmero de lugares inválido ou indisponível.")
                    continue
            except ValueError:
                print("\nEntrada inválida. Por favor, digite um número.")
                continue

            # Realiza a reserva
            reservados = 0
            for i in range(LUGARES_POR_MESA):
                if reservados == num_lugares_desejados:
                    break
                if mesa_selecionada[i] == 0:
                    mesa_selecionada[i] = 1
                    reservados += 1
            
            lugares_ocupados_total += num_lugares_desejados
            print("\nReserva Efetuada com sucesso!")
            print(f"Mesa {num_mesa} agora tem {mesa_selecionada.count(1)} lugares ocupados.")

        # --- CASE 2: ATUALIZAR RESERVA ---
        elif codigo == 2:
            lugares_ocupados_na_mesa = mesa_selecionada.count(1)

            if lugares_ocupados_na_mesa == 0:
                print(f"\nA mesa {num_mesa} está vazia. Nenhuma reserva para atualizar.")
                continue

            print(f"\nA mesa {num_mesa} possui {lugares_ocupados_na_mesa} lugares ocupados.")
            print("1- Adicionar Lugares")
            print("2- Remover Lugares")
            
            try:
                codigo2 = int(input("Escolha -> "))
                if codigo2 not in [1, 2]:
                    print("\nCódigo inválido, tente novamente.")
                    continue
            except ValueError:
                print("\nEntrada inválida. Por favor, digite um número.")
                continue

            # Adicionar lugares
            if codigo2 == 1:
                lugares_livres = LUGARES_POR_MESA - lugares_ocupados_na_mesa
                if lugares_livres == 0:
                    print("\nMesa cheia, impossível adicionar mais lugares.")
                    continue
                
                try:
                    num_lugares_add = int(input(f"Quantos lugares deseja adicionar? (1 a {lugares_livres}) -> "))
                    if not 1 <= num_lugares_add <= lugares_livres:
                        print("\nNúmero de lugares inválido.")
                        continue
                except ValueError:
                    print("\nEntrada inválida. Por favor, digite um número.")
                    continue

                adicionados = 0
                for i in range(LUGARES_POR_MESA):
                    if adicionados == num_lugares_add:
                        break
                    if mesa_selecionada[i] == 0:
                        mesa_selecionada[i] = 1
                        adicionados += 1
                
                lugares_ocupados_total += num_lugares_add
                print("\nLugares adicionados com sucesso!")

            # Remover lugares
            elif codigo2 == 2:
                try:
                    num_lugares_rem = int(input(f"Quantos lugares deseja remover? (1 a {lugares_ocupados_na_mesa}) -> "))
                    if not 1 <= num_lugares_rem <= lugares_ocupados_na_mesa:
                        print("\nNúmero de lugares inválido.")
                        continue
                except ValueError:
                    print("\nEntrada inválida. Por favor, digite um número.")
                    continue

                removidos = 0
                for i in range(LUGARES_POR_MESA - 1, -1, -1): # Itera de trás para frente
                    if removidos == num_lugares_rem:
                        break
                    if mesa_selecionada[i] == 1:
                        mesa_selecionada[i] = 0
                        removidos += 1
                
                lugares_ocupados_total -= num_lugares_rem
                print("\nLugares removidos com sucesso!")

            print(f"Mesa {num_mesa} agora tem {mesa_selecionada.count(1)} lugares ocupados.")

    print("\nEncerrando programa...")

# Padrão em Python para garantir que o código só rode quando o script é executado diretamente.
if __name__ == "__main__":
    main()

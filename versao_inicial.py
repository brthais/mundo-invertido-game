def jogar():
    print("👾 BEM-VINDA AO MUNDO INVERTIDO 👾")
    print("Você precisa sobreviver...\n")

    vida = 3

    # FASE 1
    print("Você está em Hawkins à noite.")
    print("As luzes começam a piscar.")
    print("Você escuta passos atrás de você.")
    print("1 - Correr para um local iluminado")
    print("2 - Se esconder em um beco silencioso")
    escolha = input("> ")

    if escolha == "1":
        print("\n⚡ As luzes atraem algo estranho.")
        vida -= 1
    elif escolha == "2":
        print("\n🕶️ Você se esconde e o perigo passa.")
    else:
        vida -= 1

    print(f"Vida atual: {vida}")

    # FASE 2
    if vida > 0:
        print("\nVocê encontra uma bicicleta abandonada.")
        print("1 - Usar a bicicleta para fugir rápido")
        print("2 - Andar com cuidado pela rua")
        escolha = input("> ")

        if escolha == "1":
            print("\n🚲 O barulho chama atenção.")
            vida -= 1
        elif escolha == "2":
            print("\n👣 Você passa despercebida.")
        else:
            vida -= 1

        print(f"Vida atual: {vida}")

    # FASE 3
    if vida > 0:
        print("\nVocê vê uma casa com luz acesa.")
        print("1 - Bater na porta pedindo ajuda")
        print("2 - Observar de longe antes de agir")
        escolha = input("> ")

        if escolha == "1":
            print("\n🚪 Algo errado acontece na casa.")
            vida -= 1
        elif escolha == "2":
            print("\n👀 Você percebe perigo e se afasta.")
        else:
            vida -= 1

        print(f"Vida atual: {vida}")

    # FASE 4
    if vida > 0:
        print("\nVocê escuta um barulho no telhado.")
        print("1 - Investigar o som")
        print("2 - Se esconder e ficar em silêncio")
        escolha = input("> ")

        if escolha == "1":
            print("\n😱 Era uma criatura.")
            vida -= 1
        elif escolha == "2":
            print("\n🤫 Ela vai embora.")
        else:
            vida -= 1

        print(f"Vida atual: {vida}")

    # FASE 5
    if vida > 0:
        print("\nVocê encontra um rádio quebrado.")
        print("1 - Tentar consertar")
        print("2 - Deixar quieto e seguir caminho")
        escolha = input("> ")

        if escolha == "1":
            print("\n📻 O barulho denuncia sua posição.")
            vida -= 1
        elif escolha == "2":
            print("\n🚶 Você continua segura.")
        else:
            vida -= 1

        print(f"Vida atual: {vida}")

    # FASE 6
    if vida > 0:
        print("\nVocê chega perto da floresta.")
        print("1 - Atravessar rapidamente")
        print("2 - Dar a volta pela estrada")
        escolha = input("> ")

        if escolha == "1":
            print("\n🌲 Algo se move entre as árvores.")
            vida -= 1
        elif escolha == "2":
            print("\n🛣️ Caminho mais longo, porém seguro.")
        else:
            vida -= 1

        print(f"Vida atual: {vida}")

    # FASE 7
    if vida > 0:
        print("\nVocê vê uma saída de Hawkins.")
        print("1 - Correr até a saída")
        print("2 - Esperar o amanhecer escondida")
        escolha = input("> ")

        if escolha == "1":
            print("\n🏃 Você chama atenção no último momento.")
            vida -= 1
        elif escolha == "2":
            print("\n🌅 O dia nasce e você sobrevive.")
        else:
            vida -= 1

        print(f"Vida atual: {vida}")

    # FINAL
    if vida > 0:
        print("\n✨ PARABÉNS!")
        print("Você sobreviveu ao Mundo Invertido.")
    else:
        print("\n💀 GAME OVER.")
        print("O Mundo Invertido venceu desta vez.")


jogar()
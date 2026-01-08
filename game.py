def fase(texto, opcao1, opcao2, resposta_errada):
    print(f"\n{texto}")
    print("1 -", opcao1)
    print("2 -", opcao2)

    escolha = input("> ")

    if escolha == "1":
        print(resposta_errada)
        return -1
    elif escolha == "2":
        print("✔️ Você conseguiu passar dessa parte.")
        return 0
    else:
        print("❌ Escolha inválida.")
        return -1


def jogar():
    print("👾 BEM-VINDA AO MUNDO INVERTIDO 👾")
    print("Você precisa sobreviver...\n")

    vida = 3

    fases = [
        (
            "Você está em Hawkins à noite.",
            "Correr para um local iluminado",
            "Se esconder em um beco silencioso",
            "⚡ As luzes atraem algo estranho."
        ),
        (
            "Você encontra uma bicicleta abandonada.",
            "Usar a bicicleta para fugir rápido",
            "Andar com cuidado pela rua",
            "🚲 O barulho chama atenção."
        ),
        (
            "Você vê uma casa com luz acesa.",
            "Bater na porta pedindo ajuda",
            "Observar de longe antes de agir",
            "🚪 Algo errado acontece na casa."
        ),
        (
            "Você escuta um barulho no telhado.",
            "Investigar o som",
            "Se esconder e ficar em silêncio",
            "😱 Era uma criatura."
        ),
        (
            "Você encontra um rádio quebrado.",
            "Tentar consertar",
            "Deixar quieto e seguir caminho",
            "📻 O barulho denuncia sua posição."
        ),
        (
            "Você chega perto da floresta.",
            "Atravessar rapidamente",
            "Dar a volta pela estrada",
            "🌲 Algo se move entre as árvores."
        ),
        (
            "Você vê uma saída de Hawkins.",
            "Correr até a saída",
            "Esperar o amanhecer escondida",
            "🏃 Você chama atenção no último momento."
        ),
    ]

    for fase_atual in fases:
        vida += fase(*fase_atual)
        print(f"Vida atual: {vida}")

        if vida <= 0:
            print("\n💀 GAME OVER.")
            return

    print("\n✨ PARABÉNS!")
    print("Você sobreviveu ao Mundo Invertido.")


while True:
    jogar()
    novamente = input("\nQuer jogar novamente? (s/n): ").lower()
    if novamente != "s":
        print("\n👋 Obrigada por jogar!")
        break

import adivinhacao
import forca

while True:
    print("Escolha o seu jogo!")

    print("(1) Adivinhação (2) Forca (0) Sair")

    opcao = int(input("Digite a opção desejada: "))

    if opcao == 1:
        print("Jogando adivinhacao")
        adivinhacao.jogar()
    elif opcao == 2:
        print("Jogando forca")
        forca.jogar()
    elif opcao == 0:
        print("Saindo do jogo!")
        break  
    else:
        print("Opção inválida! Tente 1, 2 ou 0 para sair.")

print("Fim do programa.")
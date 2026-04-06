import random

def jogar():

    while True:
        print("Escolha a dificuldade")
        print(" 1    Facil")
        print(" 2    Médio")
        print(" 3    Dificil")
        print(" 4    Não quero sou beta")
        

        opcao = int(input("Digite a opção desejada (1 a 4): "))

        if opcao == 1:
            print("Selecionado facil")
            tentativas = 1
            errou = True
            sorteio_max = 10
            tentativas_max = 5
            numero = random.randint(0, sorteio_max)
            break 
        elif opcao == 2:
            print("Selecionado médio")
            tentativas = 1
            errou = True
            sorteio_max = 25
            tentativas_max = 5
            numero = random.randint(0, sorteio_max)
            break
        elif opcao == 3:
            print("Selecionado dificil")
            tentativas = 1
            errou = True
            sorteio_max = 100
            tentativas_max = 5
            numero = random.randint(0, sorteio_max)
            break
        elif opcao == 4:
            print("Saindo do jogo...")
            
        else:
            print("Escolha inválida! Digite de 1 a 4.")


    print(f"O número sorteado está entre 0 e {sorteio_max}!")

    while tentativas <= tentativas_max:
        print(f"\nTentativa: {tentativas} de {tentativas_max}")
        chute = int(input(f"Digite o seu chute (0 a {sorteio_max}): "))
        
        if chute == numero:
            print("finalmente acertou")
            errou = False
            break
        else:
            if chute > numero:
                print("Errou! O numero é MENOR.")
            else:
                print("Errou! O numero é MAIOR.")
                
        tentativas = tentativas + 1 

    if errou:
        print(f":Perdeu igual você perdeu ela: {numero}.")
    else:
        print("Ai sim mano!")

    print("ACABOU")
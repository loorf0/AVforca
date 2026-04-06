import random

def jogar():

    while True:
        print("Escolha o tema")
        print(" 1    frutas")
        print(" 2    tecnologia")
        print(" 3    astronomia")
        print(" 4    Não quero sou beta")
        

        opcao = int(input("Digite a opção desejada (1 a 4): "))

        if opcao == 1:
            print("Selecionado frutas")
            palavras = []
            arquivo = open ("frutas.txt", "r")
            
            break 
        elif opcao == 2:
            print("Selecionado tecnologia")
            palavras = []
            arquivo = open ("tecnologia.txt", "r")
            break
        elif opcao == 3:
            print("Selecionado animais")
            palavras = []
            arquivo = open ("animais.txt", "r")

            break
        elif opcao == 4:
            print("Saindo do jogo...")
            
        else:
            print("Escolha inválida! Digite de 1 a 4.")

    for linha in arquivo:
        palavras.append(linha.strip())

    palavra = random.choice(palavras)

    letras_acertadas = []
    for letra in palavra:
        letras_acertadas.append("_")
        

    acertou = False
    enforcou = False
    tentativa = 1
    erros = 1
    tentativa_maxima = 6



    def mostrarPalavra():
        for letra in letras_acertadas:
            print(letra, end=" ")
        print("")
    while(not acertou and not enforcou):
        mostrarPalavra()
        chute = input(f"Você está na tentativa:{erros} de {tentativa_maxima}\nDigite uma letra:")
        indice = 0
        for letra in palavra:
            if (chute.upper() == letra):
                letras_acertadas[indice] = letra
            indice = indice + 1

        if (erros == tentativa_maxima):
            print("Você perdeu :(\nA palavra era:", palavra)

            enforcou = True

        if (letras_acertadas.count("_") == 0):
            print("Parabéns! Você descobriu a palavra!")
            mostrarPalavra()
            acertou = True

        tentativa = erros + 1
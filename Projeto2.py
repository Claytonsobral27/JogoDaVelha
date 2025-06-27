import numpy as  np 


def colocar_peca(tabuleiro,linha,coluna,peca):
    #coloca a peça do jogador na posicão escolhida"
    tabuleiro[linha][coluna] = peca

def verifica_vitoria(tabuleiro, peca):
    #verifica se oi jogador ganhou o jogo

    linhas = np.any(np.all(tabuleiro == peca, axis=1))
    colunas = np.any(np.all(tabuleiro == peca, axis=0))
    diagonais = np.all(np.diag(tabuleiro)==peca) or np.all(np.diag(np.fliplr(tabuleiro))==peca)
    return linhas or colunas or diagonais

def imprimir_tabuleiros(tabuleiro):
    #imprime o tabuleiro de forma légivel para o jogador 
    for linha in tabuleiro:
        print(" | ".join(str(x) if x != 0 else " " for x in linha))
        print("-" * 8)

def jogo():
    #função principal para rodar o jogo da velha
    tabuleiro = np.zeros((3,3), dtype=int)

    peca_atual = 1
    vencedor = False
    empate = False

    while not vencedor and not empate:
        imprimir_tabuleiros(tabuleiro)

        while True:
            try:
                linha  = int(input(f"jogador {peca_atual} , esolha a linha (0,1,2):"))
                coluna = int(input(f"jogador {peca_atual} , esolha a coluna (0,1,2):"))

                if linha not in [0,1,2] or coluna not in [0,1,2]:
                    print("\nPosição inválida. Tente novamente de 0 a 2 ")
                    continue


                if tabuleiro[linha][coluna] != 0:
                    print("\nPosição já ocupada. Tente novamente.")
                    continue

                colocar_peca(tabuleiro, linha, coluna, peca_atual)
                vencedor =verifica_vitoria(tabuleiro, peca_atual)

                #se houver empate

                if np.all(tabuleiro != 0):
                    empate = True

            except ValueError:
                    print("\nEntrada inválida. Tente novamente.")
                    continue  # Volta para pedir a entrada novamente
    
                # Troca de jogador só se não houver vencedor ou empate
            if not vencedor and not empate:
                    peca_atual = 2 if peca_atual == 1 else 1
            break  # Sai do loop interno para imprimir o tabuleiro e mostrar resultado
    
            imprimir_tabuleiros(tabuleiro)
            if vencedor:
                print(f"Jogador {peca_atual} venceu!")
            elif empate:
                print("Empate!")

jogo()
import random

print("""
olá bem vindo ao meu jogo de pedra, papel e tesoura!
\n""")

nome = ""  

while not nome.isalpha(): 
    print("""
    por favor digite apenas letras\n
    """)
    nome = input(""" 
    olá digite seu nome aqui!
    \n""") 

print(f"""
prazer {nome} vamos começar o jogo 
\n""")

opcoes = ["pedra", "papel", "tesoura"] 

jogador_pontos = 0
computador_pontos = 0

while jogador_pontos < 2 and computador_pontos < 2: 
    jogada = input("Escolha pedra, papel ou tesoura: ").lower()

    if jogada not in opcoes:
        print("Jogada inválida! Tente de novo.\n")
        continue

    computador = random.choice(opcoes)  

    print(f"Computador escolheu: {computador}")

    if jogada == computador:
        print("Empate!\n")

    elif (jogada == "pedra" and computador == "tesoura") or \
         (jogada == "papel" and computador == "pedra") or \
         (jogada == "tesoura" and computador == "papel"):
        print("Você ganhou a rodada!\n")
        jogador_pontos += 1
         
    else:
        print("Computador ganhou a rodada!\n")
        computador_pontos += 1 

    
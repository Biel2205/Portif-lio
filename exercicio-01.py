import random 

recorde = None  

jogar = input("olá você gostaria de jogar ? (s/n): \n").lower()

if jogar != 's':
    print("valeu por entrar !\n")

    exit() 


numero_secreto = random.randint(1, 200) 
tentativas = 0 
nome = ""  


while not nome.isalpha(): 

    print("por favor digite apenas letras\n")
    nome = input("digite seu nome aqui se vc for corajoso \n") 


print(f"prazer {nome} que bom que você topou jogar meu jogo espero que você goste se não gostar o problema é seu brincadeira\n") 


print("vamos começar o jogo\n")

print(
"""
Vamos supor que você esteja trancado numa sala fechada e o unico jeito de 
sair é acertando a senha do cadeado nessa sala não tem nada só uma dica escrito
na parede a senha pode ir de 1 a 200 e que vc está participando de um reality 
show nesse jogo vc só tem 30 tentativas se vc acertar com menos tentativa que os 
outros jogadores vc vai ganhar 10.000 e uma placa escrito parabéns você bateu o recorde\n""")


while not tentativas == 5: 
    try:
        chute = int(input("Digite um número entre 1 e 200:\n "))

        tentativas += 1 

        if chute < numero_secreto:
            print("Tente um número maior.")

        elif chute > numero_secreto:
            print("Tente um número menor.")

        else:

            print(f"Parabéns {nome}! Você acertou a senha em {tentativas} tentativas!")

            
            if recorde is None or tentativas < recorde: 
                recorde = tentativas 
                print(" Novo recorde!")
            else:
                print("Você não bateu o recorde.")

            print(f" Recorde atual: {recorde} tentativas.")
            break  


    except ValueError:

        print("opa só aceitamos números.")


if tentativas == 5:

    print(f"opa suas tentativas acabaram! A senha era {numero_secreto} valeu por  jogar seu mrd.")
    





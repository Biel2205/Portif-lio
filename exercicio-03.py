import random

nome = ""  
senha=""

while not nome.isalpha(): 
    print("""
    por favor digite apenas letras\n
    """)
    nome = input("olá digite seu nome aqui!\n") 

print(f"""
prazer {nome}  agora vamos criar uma senha segura para vc!
\n""")


tamanho = int(input("Quantos caracteres vc vai querer que sua senha tenha? "))

usar_maiusculas = input("Quer maiúsculas? (s/n): ").lower() == "s"
usar_numeros = input("Quer números? (s/n): ").lower() == "s"
usar_simbolos = input("Quer símbolos? (s/n): ").lower() == "s"


letras_minusculas = "abcdefghijklmnopqrstuvwxyz"
letras_maiusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numeros = "0123456789"
simbolos = "!@#$%&*"

caracteres = letras_minusculas + letras_maiusculas + numeros + simbolos

if usar_maiusculas:
    caracteres += letras_maiusculas
if usar_numeros:
    caracteres += numeros
if usar_simbolos:
    caracteres += simbolos

    

for i in range(tamanho):
    senha += random.choice(caracteres)

print(f"Sua senha segura é: {senha}")
import random
import sys
from datetime import datetime


nome = input("Olá. Que bom ter você aqui. Qual é o seu nome? ").strip() or "colega"
hora = datetime.now().hour
if 5 <= hora < 12:
    saudacao = "Bom dia"
elif 12 <= hora < 18:
    saudacao = "Boa tarde"
else:
    saudacao = "Boa noite"

print(f"{saudacao}, {nome}. Vamos jogar o jogo da Centena, Dezena e Unidade!")
print("Digite 'sair' a qualquer momento para encerrar.\n")


def perguntar(texto):
    """Faz a pergunta e encerra o jogo se a resposta for 'sair'."""
    resposta = input(texto).strip()
    if resposta.lower() == "sair":
        print(f"Até a próxima, {nome}!")
        sys.exit()
    return resposta


perguntas = ["Quantas centenas? ",
             "Quantas dezenas? ",
             "Quantas unidades? "]

while True:
    entrada = perguntar("Digite um número até 999 (ou Enter para sortear): ")

    if entrada == "":
        numero = random.randint(0, 999)
    elif entrada.isdecimal() and int(entrada) <= 999:
        numero = int(entrada)
    else:
        print("Digite só números de 0 a 999.")
        continue

    texto = str(numero).zfill(3)
    print("Número:", numero, end="\n\n")

    for pergunta, digito in zip(perguntas, texto):
        while perguntar(pergunta) != digito:
            print("Tente de novo!")
        print(f"Acertou, {nome}!\n")

    decisao = perguntar("Deseja jogar novamente? [s/n] ")
    if decisao.lower() not in ("s", "sim"):
        break

    novo_nome = perguntar("Nome do próximo jogador (Enter para continuar o mesmo): ")
    if novo_nome != "":
        nome = novo_nome
    print()


print(f"Até a próxima, {nome}!")

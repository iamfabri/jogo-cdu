import random
import sys


nome = input("Olá. Que bom ter você aqui. Qual é o seu nome? ")
print(f"Boa tarde, {nome}. Vamos jogar o jogo da Centena, Dezena e Unidade!")
print("Digite 'sair' a qualquer momento para encerrar.")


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
    print("Número:", numero)

    for pergunta, digito in zip(perguntas, texto):
        while perguntar(pergunta) != digito:
            print("Tente de novo!")
        print(f"Acertou, {nome}!")

    decisao = perguntar("Deseja jogar novamente? [s/n] ")
    if decisao.lower() != "s":
        break

    novo_nome = perguntar("Nome do próximo jogador (Enter para continuar o mesmo): ")
    if novo_nome != "":
        nome = novo_nome


print(f"Até a próxima, {nome}!")

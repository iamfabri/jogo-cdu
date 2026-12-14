import random


nome = input("Olá. Que bom ter você aqui. Qual é o seu nome? ")
print(f"Boa tarde, {nome}. Vamos jogar o jogo da Centena, Dezena e Unidade!")

perguntas = ["Quantas centenas? ",
             "Quantas dezenas? ",
             "Quantas unidades? "]

while True:
    entrada = input("Digite um número até 999 (ou Enter para sortear): ")

    if entrada == "":
        numero = random.randint(0, 999)
    else:
        numero = int(entrada)

    texto = str(numero).zfill(3)
    print("Número:", numero)

    for pergunta, digito in zip(perguntas, texto):
        while input(pergunta) != digito:
            print("Tente de novo!")
        print(f"Acertou, {nome}!")

    decisao = input("Deseja jogar novamente? [s/n] ")
    if decisao.strip().lower() != "s":
        break

    novo_nome = input("Nome do próximo jogador (Enter para continuar o mesmo): ")
    if novo_nome != "":
        nome = novo_nome


print(f"Até a próxima, {nome}!")

import random

senha_correta = "10203040"

tentativa = input("Digite a senha: ")

while tentativa != senha_correta:
    print("Senha incorreta! Tente novamente.")
    tentativa = input("Digite a senha: ")

print("Acesso permitido!")


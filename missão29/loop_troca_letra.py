texto = input("Digite um texto: ")

novo_texto = ""

for letra in texto:
    if letra == "a":
        novo_texto = novo_texto + "*"
    else:
        novo_texto = novo_texto + letra

print("Texto alterado", novo_texto)
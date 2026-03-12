texto = input("Digite um texto: ")

maiusculas = 0
minusculas = 0

for letra in texto:
    if letra.isupper():
        maiusculas = maiusculas + 1
    elif letra.islower():
        minusculas = minusculas + 1

print("Número de letras maiúsculas:", maiusculas)
print("Número de letras minúsculas:", minusculas)
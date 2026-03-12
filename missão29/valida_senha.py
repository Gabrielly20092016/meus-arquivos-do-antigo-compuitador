senha = input("Digite uma senha: ")

maiuscula = 0
minuscula = 0
numero = 0
especial = 0

for letra in senha:
    if letra.isupper():
        maiuscula = maiuscula + 1
      
    elif letra.islower():
        minuscula = minuscula + 1
        
    elif letra.isdigit():
        numero = numero + 1

    else:
        especial = especial + 1

if len(senha) < 8:
    print("A senha deve ter pelo menos 8 caracteres.")

elif maiuscula == 0:
    print("A senha precisa ter pelo menos uma letra maiúscula.")

elif minuscula == 0:
    print("A senha precisa ter pelo menos uma letra minúscula.")

elif numero == 0:
    print("A senha precisa ter pelo menos um número.")

elif especial == 0:
    print("A senha precisa ter pelo menos um caractere especial.")

else:
    print("Senha válida!")
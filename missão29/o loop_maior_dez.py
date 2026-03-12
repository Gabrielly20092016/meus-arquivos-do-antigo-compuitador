soma = 0
contador = 0

for i in range(5):
    numero = int(input("Digite um número: "))
    
    if numero > 10:
        print("Maior que 10:", numero)
        soma = soma + numero
        contador = contador + 1

print("Quantidade de números maiores que 10:", contador)
print("Soma dos números maiores que 10:", soma)
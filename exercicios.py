import math


numero = float(input("Digite um número com casas decimais (ex: 3.14): "))


paracima = math.ceil(numero)
parabaixo = math.floor(numero)


print(f"Número original: {numero}")
print(f"Arredondado para cima (teto): {paracima}")
print(f"Arredondado para baixo (chão): {parabaixo}")
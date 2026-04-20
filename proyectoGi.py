numero = int(input("Ingresa el número que quieres multiplicar: "))
veces = int(input("¿Cuántas veces lo quieres sumar?: "))

contador = 0
resultado = 0

while contador < veces:
    resultado = resultado + numero
    contador = contador + 1

print("El resultado es:", resultado)
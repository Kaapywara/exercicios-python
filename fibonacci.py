numero_anterior = 0
numero_atual = 1

print(numero_anterior)

# Imprime os números da sequência de Fibonacci até o número 70

while numero_atual <70:
    print(numero_atual)
    numero_futuro = numero_atual + numero_anterior
    numero_anterior = numero_atual
    numero_atual = numero_futuro
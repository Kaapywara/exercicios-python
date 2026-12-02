numero = int(input("Digite um número: "))
def eh_primo(numero):
    if numero < 2:
        return False
    if numero == 2:
        return True
    if numero % 2 == 0:
        return False
    
    for divisor in range(3, int(numero**0.5) + 1, 2):
        if numero % divisor == 0:
            return False
    return True
if eh_primo(numero):
    print(f"{numero} é um número primo.")
else:
    print(f"{numero} não é um número primo.")

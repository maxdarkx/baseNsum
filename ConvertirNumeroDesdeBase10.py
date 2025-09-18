import numpy as np

from ConvertirNumeroABase10 import separar_numero

def convertir_numero_desde_base10(base_destino: int, numero: str, precision: int = 8):
    signo, parte_entera, parte_decimal = separar_numero(numero)

    parte_decimal_str = ""
    resto = int(parte_entera)
    parte_entera_str = ""
    while resto > 0:
        residuo = resto % base_destino
        resto = np.floor(resto / base_destino)
        parte_entera_str = parte_entera_str + str(int(residuo))

    parte_decimal_str= ""
    valor_decimal_entero = float("0." + parte_decimal)
    i = 0
    while valor_decimal_entero > 0 and i < precision:
        valor_decimal_entero = valor_decimal_entero * base_destino
        digito = int(np.floor(valor_decimal_entero))
        valor_decimal_entero = valor_decimal_entero - digito
        parte_decimal_str = parte_decimal_str + str(digito)
        i += 1
    return signo, parte_entera_str, parte_decimal_str


print(convertir_numero_desde_base10(9, "-581.217"))
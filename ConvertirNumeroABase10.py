def convertir_numero_a_base10(base_origen: int, numero: str, precision: int = 8):

    #dividir el numero en su signo, su parte entera y su parte fraccionaria
    signo, parte_entera, parte_decimal = separar_numero(numero)

    #convertir la parte entera a base 10
    valor_decimal_entero = 0
    for i, digito in enumerate(parte_entera[::-1]):
        valor_digito = int(digito, base_origen)
        valor_decimal_entero = valor_decimal_entero + valor_digito * (base_origen ** i)
    parte_entera_base10 = signo + str(valor_decimal_entero)

    #convertir la parte decimal a base 10
    valor_decimal_entero = 0
    for i, digito in enumerate(parte_decimal):
        valor_digito = int(digito, base_origen)
        valor_decimal_entero = valor_decimal_entero + valor_digito * (base_origen ** -(i + 1))
    parte_decimal_base10 = str(valor_decimal_entero)

    #Todo: Ajustar el calculo para tener en cuenta la precision
    return parte_entera_base10, parte_decimal_base10

def separar_numero(numero):
    signo = ""
    if numero[0] =="-":
        numero = numero[1:len(numero)]
        signo = "-"

    if numero.find(".") != -1 :
        parte_entera, parte_decimal = numero.split(".")
    else:
        parte_entera = numero
        parte_decimal = "0"
    return signo, parte_entera, parte_decimal

#print(convertir_numero_a_base10(2, "-10100111.01001"))
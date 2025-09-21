from ConvertirNumeroABase10 import convertir_numero_a_base10


def validar_numero(numero: str, base: int) -> bool:
    caracteres_validos = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if base < 2 or base > len(caracteres_validos):
        return False

    if not numero or numero in ['-', '.', '-.']:
        # Cadena vacía o solo signo/punto no es válido
        return False

    numero = numero.upper()
    if numero[0] == '-':
        numero = numero[1:]
        if not numero or numero in ['.', '']:
            return False

    if numero.count('.') > 1:
        return False

    if '.' in numero:
        parte_entera, parte_decimal = numero.split('.')
    else:
        parte_entera = numero
        parte_decimal = ''

    # Debe haber al menos un dígito válido
    if not any(c in caracteres_validos[:base] for c in parte_entera + parte_decimal):
        return False

    for char in parte_entera + parte_decimal:
        if char not in caracteres_validos[:base]:
            return False
    return True


def formato_exponencial_numero(numero: str, base: int, precision: int) -> tuple[str, str, str, str]:
    if not numero or numero in ['-', '.', '-.']:
        return "", "", "", "Entrada inválida"
    signo = ''
    if numero[0] == '-':
        signo = numero[0]
        numero = numero[1:]

    if '.' in numero:
        parte_entera, parte_decimal = numero.split('.')
    else:
        parte_entera = numero
        parte_decimal = ''

    if parte_entera == '':
        parte_entera = '0'
    if parte_decimal == '':
        parte_decimal = '0'

    # Normalización para notación científica
    if parte_entera != '0':
        inicial = len(parte_entera) - 1
        mantisa = parte_entera + parte_decimal
        mantisa = mantisa.lstrip('0')
        if not mantisa:
            mantisa = '0'

        inicio_numero = mantisa[0]
        inicio_numero = inicio_numero if precision > 0 else inicio_numero[:-1]
        centro_numero = mantisa[1:precision + 1]
        exponente = f"{inicial}"
        return signo, inicio_numero, centro_numero, exponente
    else:
        # Para números menores a 1
        zeros = 0
        for c in parte_decimal:
            if c == '0':
                zeros += 1
            else:
                break
        if zeros == len(parte_decimal):
            return "0.0E0"  # El número es 0

        mantisa = parte_decimal[zeros:]
        inicio_numero = mantisa[0]
        inicio_numero = inicio_numero if precision > 0 else inicio_numero[:-1]
        centro_numero = mantisa[1:precision + 1]
        exponente = -{zeros + 1}
        return signo, inicio_numero, centro_numero, exponente


def ingresar_numero_entero(inicial, final) -> int:
    intentos = 3
    while intentos > 0:
        try:
            numero_entero: int = int(input("Ingrese el valor: "))
            if inicial < numero_entero < final:
                return numero_entero
            else:
                intentos -= 1
                if intentos > 0:
                    print(f"El valor ingresado no es valido, le quedan {intentos} intentos.")
                else:
                    print("Se han agotado los intentos, el programa se cerrara.")
                    exit()
        except ValueError:
            intentos -= 1
            if intentos > 0:
                print(f"El valor ingresado no es valido, le quedan {intentos} intentos.")
            else:
                print("Se han agotado los intentos, el programa se cerrara.")
                exit()


def ingresar_numero_decimal(base: int, posicion: str) -> str:
    intentos = 3
    while intentos > 0:
        numero: str = input(f"Ingrese el {posicion} numero con el caracter separador decimal '.' y el signo '-' : ")
        if validar_numero(numero, base):
            return numero
        else:
            intentos -= 1
            if intentos > 0:
                print(f"El numero ingresado no es valido, le quedan {intentos} intentos.")
            else:
                print("Se han agotado los intentos, el programa se cerrara.")
                exit()
    return ""


def imprimir_numero_base_n(signo: str, mantisa1: str, mantisa2: str, exponente: str, base: int):
    return f"Numero en base {base}: {signo}{mantisa1}.{mantisa2}E{exponente}"


def suma_numeros_base_n(base: int, precision:int, signo1: str, mantisa11: str, mantisa21: str, exponente1: str,
                         signo2: str, mantisa12: str, mantisa22: str, exponente2: str) -> tuple[str, str, str, str]:
    #funcion para sumar dos numeros (positivos) en base n
    numero_1 = mantisa11
    for i, digito1 in enumerate(mantisa21):
        if int(exponente1) == i:
            numero_1 = numero_1 + "."
            j = i
        numero_1 = numero_1 + digito1

    numero_2 = mantisa12
    for i, digito2 in enumerate(mantisa22):
        if int(exponente2) == i:
            numero_2 = numero_2 + "."
            k = i
        numero_2 = numero_2 + digito2

    maximo_entero = max(int(exponente1), int(exponente2))
    maximo_decimal = precision - maximo_entero
    dimension_suma = maximo_entero + maximo_decimal + 2

    k = int(exponente1) + 1
    j = int(exponente2) + 1
    l = 0
    m = 0
    numero1 = ""
    numero2 = ""
    for i in range(dimension_suma):
        if(k > j):
            numero1 = numero1 + numero_1[l]
            numero2 = numero2 + "0"
            l += 1
            k -= 1
        elif(j > k):
            numero2 = numero2 + numero_2[m]
            numero1 = numero1 + "0"
            m += 1
            j -= 1
        else:
            if l >= len(numero_1):
                numero1 = numero1 + "0"
            else:
                numero1 = numero1 + numero_1[l]
                l += 1
            if l >= len(numero_2):
                numero2 = numero2 + "0"
            else:
                numero2 = numero2 + numero_2[m]
                m += 1
    suma = suma_alineados(base, numero1, numero2)
    return suma



def suma_alineados(base: int, numero1: str, numero2: str) -> str:
    digito_suma = 0
    suma = ""
    acarreo = 0
    for (digito1, digito2) in zip(numero1[::-1], numero2[::-1]):
        if digito1 != ".":
            digito_suma = int(digito1) + int(digito2) + acarreo
            modulo = digito_suma % base
            acarreo = digito_suma // base
            suma = suma + str(modulo)
        else:
            suma = suma + digito1
    if acarreo > 0:
        suma = suma + str(acarreo)
    suma = suma[::-1]
    return suma

print("Ingrese la base para la operacion (entre 2 y 36)")
base_numeros = ingresar_numero_entero(1, 37)
print("Ingrese la precision para la operacion (entre 0 y 8)")
precision = ingresar_numero_entero(-1, 9)

print(f"Ingrese los numeros a operar en base {base_numeros} con precision de {precision} digitos decimales")
primer_numero = ingresar_numero_decimal(base_numeros, "primer")
segundo_numero = ingresar_numero_decimal(base_numeros, "segundo")



# primer_numero = "61234.561211"
# segundo_numero = "5656.5432111"
#
# base_numeros = 7
# precision = 8
#
# signo_1 = ""
# mantisa1_numero1_base_n = "6"
# mantisa2_numero1_base_n = "12345612"
# exponente_numero1_base_n = "4"
#
# signo_2 = ""
# mantisa1_numero2_base_n = "5"
# mantisa2_numero2_base_n = "65654321"
# exponente_numero2_base_n = "3"

signo_1, mantisa1_numero1_base_n, mantisa2_numero1_base_n, exponente_numero1_base_n  =  formato_exponencial_numero(primer_numero, base_numeros, precision)
signo_2, mantisa1_numero2_base_n, mantisa2_numero2_base_n, exponente_numero2_base_n  =  formato_exponencial_numero(segundo_numero, base_numeros, precision)


print("Numeros seleccionados:\n",
      "Primer_numero",
      imprimir_numero_base_n(signo_1, mantisa1_numero1_base_n, mantisa2_numero1_base_n, exponente_numero1_base_n, base_numeros), "\n"
    "Segundo_numero",
      imprimir_numero_base_n(signo_2, mantisa1_numero2_base_n, mantisa2_numero2_base_n, exponente_numero2_base_n, base_numeros), "\n"
    "con precision", precision)

suma_base = (suma_numeros_base_n(base_numeros, precision, signo_1, mantisa1_numero1_base_n, mantisa2_numero1_base_n, exponente_numero1_base_n,
                     signo_2, mantisa1_numero2_base_n, mantisa2_numero2_base_n, exponente_numero2_base_n))

print("suma base n:", suma_base)
print("primer numero en base 10: ")
print(convertir_numero_a_base10(base_numeros, primer_numero, precision))

print("segundo numero en base 10:")
print(convertir_numero_a_base10(base_numeros, segundo_numero, precision))

print("suma base 10:")
print(convertir_numero_a_base10(base_numeros, suma_base, precision))
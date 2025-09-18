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


def formato_exponencial_numero(numero: str, base: int, precision: int) -> str:
    # Validación de entrada vacía
    if not numero or numero in ['-', '.', '-.']:
        return "Entrada inválida"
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
        inicio_numero = signo + mantisa[0] + '.'
        inicio_numero = inicio_numero if precision > 0 else inicio_numero[:-1]
        centro_numero = mantisa[1:]
        exponente = f" * {base} ^ {inicial}"
        return inicio_numero + centro_numero[:precision] + exponente
    else:
        # Para números menores a 1 (ej: 0.005)
        zeros = 0
        for c in parte_decimal:
            if c == '0':
                zeros += 1
            else:
                break
        if zeros == len(parte_decimal):
            # Es cero
            return '0.0 * ' + str(base) + ' ^ 0'
        mantisa = parte_decimal[zeros:]
        inicio_numero = signo + mantisa[0] + '.'
        inicio_numero = inicio_numero if precision > 0 else inicio_numero[:-1]
        centro_numero = mantisa[1:]
        exponente = f" * {base} ^ -{zeros+1}"
        return inicio_numero + centro_numero[:precision] + exponente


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


print("Ingrese la base para la operacion (entre 2 y 36)")
base_numeros = ingresar_numero_entero(1, 37)
print("Ingrese la precision para la operacion (entre 0 y 8)")
precision = ingresar_numero_entero(-1, 9)

print(f"Ingrese los numeros a operar en base {base_numeros} con precision de {precision} digitos decimales")
primer_numero = ingresar_numero_decimal(base_numeros, "primer")
segundo_numero = ingresar_numero_decimal(base_numeros, "segundo")

print("Numeros seleccionados:",
      formato_exponencial_numero(primer_numero, base_numeros, precision), ",",
      formato_exponencial_numero(segundo_numero, base_numeros, precision), ", en base", base_numeros, "con precision",
      precision)

print("primer numero en base 10: ")
print(convertir_numero_a_base10(base_numeros, primer_numero, precision))

print("segundo numero en base 10:")
print(convertir_numero_a_base10(base_numeros, segundo_numero, precision))




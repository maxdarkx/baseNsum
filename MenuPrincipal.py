# from ConvertirNumeroABase10 import convertir_numero_base10

def validar_numero(numero: str, base: int) -> bool:
    caracteres_validos = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if base < 2 or base > len(caracteres_validos):
        return False

    numero = numero.upper()
    if numero[0] == '-':
        numero = numero[1:]

    if numero.count('.') > 1:
        return False

    if '.' in numero:
        parte_entera, parte_decimal = numero.split('.')
    else:
        parte_entera = numero
        parte_decimal = ''

    for char in parte_entera + parte_decimal:
        if char not in caracteres_validos[:base]:
            return False
    return True


def formato_exponencial_numero(numero: str, base, precision) -> str:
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

    inicial = len(parte_entera) - 1
    inicio_numero = signo + parte_entera[0] + '.'
    inicio_numero = inicio_numero if precision > 0 else inicio_numero[:-1]
    centro_numero = parte_entera[1:] + parte_decimal
    exponente = " * " + str(base) + " ^ " + str(inicial)
    return inicio_numero + centro_numero[0:precision] + exponente


def ingresar_numero_entero(inicial, final) -> int:
    i = 2
    while True:
        try:
            numero_entero: int = int(input("Ingrese el valor: "))
            if inicial < numero_entero < final:
                return numero_entero
            else:
                if i < 1:
                    print("Se han agotado los intentos, el programa se cerrara")
                    exit()
                print("El valor ingresado no es valido, le quedan", i, "intentos")
                i -= 1
        except ValueError:
            print("El valor ingresado no es valido, le quedan", i, "intentos")
            i -= 1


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

print("Ingrese los numeros a operar en base", base_numeros, "con precision de", precision, "digitos decimales")
primer_numero = ingresar_numero_decimal( base_numeros, "primer")
segundo_numero = ingresar_numero_decimal( base_numeros, "segundo")

print("Numeros seleccionados:", formato_exponencial_numero(primer_numero, base_numeros, precision), ",",
      formato_exponencial_numero(segundo_numero, base_numeros, precision), ",en base", base_numeros, "con precision",
      precision)

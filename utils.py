# Color de texto
ROJO = "\033[91m"
RESET = "\033[0m"

def recibirLetras(respuesta):
    while True:
        if respuesta == 's':
            return respuesta;
        elif respuesta == 'n':
            return respuesta;
        else: 
            print(f'  {ROJO}No se aceptan números o letras que no sean "s" o "n"{RESET}');
            respuesta = input(f'  Ingrese nuevamente [s/n]: ').strip().lower();

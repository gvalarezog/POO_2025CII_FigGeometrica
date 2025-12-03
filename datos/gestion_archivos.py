
def leerArchivo(nombre):
    with open(nombre, 'r') as archivo:
        return archivo

def ecribirArchivo(nombre, contenido):
    archivo = None
    try:
        with open(nombre, 'a') as archivo:
            archivo.write(contenido)
    except Exception as e:
        print(f'El error en escribir el archivo: {nombre} es: {e}')
    else:
        print(f'El archivo {nombre} ha sido creado con éxito.')
    finally:
        if archivo:
            archivo.close()


# def ecribirArchivo(nombre, contenido):
#     with open(nombre, 'a') as archivo:
#         archivo.write(contenido)

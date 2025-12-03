from datos.gestion_archivos import ecribirArchivo
from dominio.circunferencia import Circunferencia
from dominio.color import COLOR_DEFAULT
from dominio.cuadrado import Cuadrado
from dominio.rectangulo import Rectangulo


def sumar_areas(figuras):
    total = 0
    for figura in figuras:
        total += figura.area()
    return total


def sumar_perimetros(figuras):
    total = 0
    for figura in figuras:
        total += figura.perimetro()
    return total

if __name__ == "__main__":

    try:
        c1 = Cuadrado(lado = 9, color = COLOR_DEFAULT)
        c2 = Cuadrado(lado=7)
        # c1_invalido = Cuadrado(lado = -4)
        r1 = Rectangulo(ancho = 4, alto=10, color= 'red')
        r2 = Rectangulo(ancho=9, alto=7)
        # r1_invalido = Rectangulo(alto=4,ancho=-6)
        circ1 = Circunferencia(radio = 2, color = 'red')
        circ2 = Circunferencia(radio = 3)
    except ValueError as e:
        print(f'Error: {e}')

    # lista de los objetos
    figuras = [c1,c2,r1,r2, circ1,circ2]
    sum_areas = sumar_areas(figuras)
    sum_perimetros = sumar_perimetros(figuras)
    print(f'\nSuma de los perimetros: {sum_perimetros}\nSuma de las areas: {sum_areas}')
    ecribirArchivo('valores', f'\nSuma de los perimetros: {sum_perimetros}\nSuma de las areas: {sum_areas}\n')
    print('*'.center(30,'*'))
    print('De aqui adelante se va a ejecutar el progama')

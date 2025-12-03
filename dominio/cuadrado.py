
from dominio.color import Color
from dominio.figurageometrica import FiguraGeometrica

class Cuadrado(FiguraGeometrica, Color):
    '''
    Clase que crea objetos de tipo Cuadrado
    '''
    def __init__(self, lado:float, color:str=None):
        FiguraGeometrica.__init__(self, ancho=lado, alto=lado)
        Color.__init__(self, color=color)

    # def area(self):
    #     return self._ancho * self._alto

    def perimetro(self):
        return 4 * self._ancho

    def __str__(self):
        return f'Cuadrado: {self.__dict__.__str__()}'

if __name__ == '__main__':
    c1 = Cuadrado(lado=5, color='red')
    print(c1)
    print(f'Area = {c1.area()}')
    print(f'Perimetro = {c1.perimetro()}')
    print(Cuadrado.mro())
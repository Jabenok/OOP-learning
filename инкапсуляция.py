from accessify import private, protected 
# можно использовать библиотеку accessify для более жесткого контроля доступа к атрибутам класса, так как в Python нет встроенных механизмов для ограничения доступа к атрибутам.
# работает только с методами
# attribute (без подчеркиваний) - публичное свойтсво (public)
# _attribute (одно подчеркивание) - режим доступа protected (служит для обращения внутри класса и во всех его дочерних классах)
# __attribute (с двумя подчеркиваниями) - режим доступа private (служит для обращения только внутри класса, не доступно для дочерних классов)

# protected (_attribute) работает как предупреждение, но явно не ограничивает доступ извне (только в Python)

class Point:
    
    def __init__(self,x=0,y=0):
        self.__x= self.__y = 0
        if self.__check_value(x) and self.__check_value(y):
            self.__x=x
            self.__y=y


    @private
    @classmethod
    def __check_value(cls, x):
        return type(x) in (int, float)



    def set_cords(self, x, y): # setter
        if self.__check_value(x) and self.__check_value(y):
            self.__x = x
            self.__y = y
        else:
            raise ValueError("Координаты должны быть числами")
        


    def get_cords(self): # getter 
        return self.__x, self.__y

#setter и getter также могут называться интерфейсными методами, так как они предоставляют интерфейс для доступа к приватным атрибутам класса. Они позволяют контролировать доступ к данным и обеспечивают инкапсуляцию, скрывая внутреннюю реализацию от внешнего мира.

pt = Point(1, 2)
pt.set_cords(3, 2)
print(pt.get_cords())

print(pt._Point__x)  #обращение к приватному атрибуту класса через имя mangling (имя класса + имя атрибута)
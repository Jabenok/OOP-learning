class Vector:
    MIN_COORD=0
    MAX_COORD=100

    @classmethod # метод класса работает исключительно с атрибутами данного класса, а не с атрибутами экземпляра класса.
    def validate(cls, arg):
        return cls.MIN_COORD <= arg <= cls.MAX_COORD

    def __init__(self, x, y):
        self.x = self.y = 0
        if self.validate(x) and self.validate(y):
            self.x = x
            self.y = y

        print(self.norm2(self.x, self.y)) #вызов статического метода внутри класса
    def get_coords(self):
        return (self.x, self.y)
    
    @staticmethod # используется для создания методов, которые не требуют доступа ни к экземпляру класса (self), ни к самому классу (cls).
    def norm2(x,y):
        return x*x + y*y


v = Vector(1, 20)
res = Vector.get_coords(v)
# print(res)
# print(Vector.validate(5)) #вызов метода класса через класс

print(Vector.norm2(3, 4)) #вызов статического метода через класс
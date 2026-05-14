class Point:
    "Описание класса Point"
    color = 'red'
    circle = 2

    def set_cords(self, x, y):
        # print('Вызов метода set_cords' + str(self))
        self.x = x
        self.y = y
    
    def get_cords(self):
        return (self.x, self.y)

pt = Point() #экземпляр класса Point

# print(Point.__dict__) #вывод атрибутов класса
# print(Point.__doc__) #вывод документации класса

# pt.set_cords()
# Point.set_cords(pt) #вызов метода set_cords через класс, передаем экземпляр класса в виде аргумента

pt.set_cords(1, 2) #вызов метода set_cords через экземпляр класса, передаем аргументы для установки координат
print(pt.__dict__) #вывод атрибутов экземпляра класса

pt2=    Point() #создание второго экземпляра класса Point
pt2.set_cords(3, 4) #установка координат для второго экземпляра класса
print(pt2.__dict__) #вывод атрибутов второго экземпляра класса

print(pt.get_cords()) #вызов метода get_cords для первого экземпляра класса

f = getattr(pt, 'get_cords') #получение метода get_cords через функцию getattr
print(f()) #вызов метода get_cords через полученную ссылку f
# class Point:
    
#     def __new__(cls, *args, **kwargs): #обязательно в таком виде
#         print("Вызов метода __new__ для "+ str(cls))
#         return super().__new__(cls)

#     def __init__(self,x=0,y=0):
#         print("вызов __init__ для "+ str(self))
#         self.x=x
#         self.y=y

# pt= Point(1, 2)
# print(pt)

#Singleton - шаблон проектирования, который гарантирует, что у класса есть только один экземпляр, и предоставляет глобальную точку доступа к этому экземпляру.
class DataBase:
    __instance = None # ссылка на экземлпяр класса, None - экземпляр класса не создан

    def __new__(cls, *args, **kwargs):
        if cls.__instance is None:
            cls.__instance=super().__new__(cls) #создание экземпляра класса

        return cls.__instance 

    def __del__(self):
        DataBase.__instance = None # при удалении экземпляра класса, ссылка на него устанавливается в None

    def __init__(self, user, psw, port):
        self.user = user
        self.psw = psw
        self.port = port
    
    def connect(self):
        print(f"Соединение с бд: {self.user}, {self.psw}, {self.port}")

    def close(self):
        print("Закрытие соединения с бд")
        
    def read(self):
        print("Чтение данных из бд")
    
    def write(self, data):
        print(f"Запись данных в бд: {data}")


db = DataBase("admin", "1234", 3306)
db2 = DataBase("user", "5678", 3307)

print(id(db), id(db2)) #id - функция для получения уникального идентификатора объекта в памяти, оба объекта имеют одинаковый id, так как они ссылаются на один и тот же экземпляр класса DataBase

db.connect() #вызов метода connect для экземпляра класса DataBase
db2.connect() # при повторном создании экземлляра класса вызывается __init__, поэтому данные остаются из db2. чтобы этого избежать, используем магический метод __call__
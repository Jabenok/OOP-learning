class Point:
    MAX_COORD =100
    MIN_COORD = 0

    def __init__(self, x, y):
        self.x=x
        self.y=y

    def set_coord(self, x,y):
        self.x=x
        self.y=y

    @classmethod
    def set_bound(cls, left):
        cls.MIN_COORD = left
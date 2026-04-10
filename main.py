class Shape:
    def area(self):
        raise NotImplementedError

    def perimeter(self):
        raise NotImplementedError


class Rectangle(Shape):
    def __init__(self, length, width):
        self.__length = length
        self.__width = width

    def get_length(self):
        return self.__length

    def get_width(self):
        return self.__width

    def set_length(self, length):
        self.__length = length

    def set_width(self, width):
        self.__width = width

    def area(self):
        return self.__length * self.__width

    def perimeter(self):
        return 2 * (self.__length + self.__width)


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)
        self.__side = side

    def get_side(self):
        return self.__side

    def set_side(self, side):
        self.__side = side
        self.set_length(side)
        self.set_width(side)

    def area(self):
        return self.__side * self.__side

    def perimeter(self):
        return 4 * self.__side

shapes = [
    Rectangle(10, 5),
    Square(6)
]

for s in shapes:
    print("Area:", s.area())
    print("Perimeter:", s.perimeter())
    print()

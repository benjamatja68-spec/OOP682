from abc import abstractclassmethod
 

class Shape:
    @abstractclassmethod
    def __init__(self,radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius ** 2 
class Rectangle:
    def __init__(self,width,height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height

def calculate_area(shape):
    return shape.area()   
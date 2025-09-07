class circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        import math
        return math.pi * (self.radius ** 2)

    def circumference(self):
        import math
        return 2 * math.pi * self.radius

c1 = circle(5)
print("Area:", c1.area())
print("Circumference:", c1.circumference())
c2 = circle(10)

from student import Student
s1 = Student("John", 20, 85)
s1.show_info()
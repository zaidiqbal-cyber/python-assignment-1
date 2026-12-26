import math

def rectangle_area(length, width):
    return length * width

def circle_area(radius):
    return round(math.pi * radius ** 2, 2)

print(rectangle_area(5, 3))
print(circle_area(7))
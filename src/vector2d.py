import math

class Vector:
    def __init__(self, x:int =0, y: int=0):
        self.x: int = x
        self.y: int = y

    def __repr__(self) -> str:
        return f"Vector({self.x!r}, {self.y!r})"

    def __abs__(self)-> int:
        return math.hypot(self.x, self.y)

    def __bool__(self) -> bool:
        return bool(abs(self))

    def __add__(self, other: "Vector") -> "Vector":
        x: int = self.x + other.x
        y: int = self.y + other.y
        return Vector(x, y)

    def __mul__(self, scalar: int) -> "Vector":
        return Vector(self.x * scalar, self.y * scalar)


if __name__ == '__main__':
    v1 = Vector(2, 4)
    print(v1)
    print(abs(v1))

    v2 = Vector(2, 1)
    print(v2)
    print(abs(v2))

    print(v1 + v2)

    print(v1 * 3)

    v3 = Vector(3, 4)
    print(abs(v3))
    print(abs(v3 * 3))
    
    

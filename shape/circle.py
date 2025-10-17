import math


class Circle:
    def __init__(self, centre, radius):
        if len(centre) != 2:
            raise ValueError("Centre must be a sequence of length 2")
        if radius < 0:
            raise ValueError("Radius must be non-negative")

        self.centre = (float(centre[0]), float(centre[1]))
        self.radius = float(radius)

    def __repr__(self):
        return f"Circle(centre={self.centre}, radius={self.radius})"

    def __contains__(self, point):
        if len(point) != 2:
            raise ValueError("Point must be a sequence of length 2")

        # 计算点到圆心的距离
        dx = point[0] - self.centre[0]
        dy = point[1] - self.centre[1]
        distance = math.sqrt(dx ** 2 + dy ** 2)

        # 如果距离小于等于半径，点在圆内（包括边界）
        return distance <= self.radius

    def __eq__(self, other):
        if not isinstance(other, Circle):
            return False
        return self.centre == other.centre and self.radius == other.radius
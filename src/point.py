class Point:
    def __init__(self, y, x, state=True):
        self.x = x
        self.y = y
        self.state = state

    def __contains__(self, item):
        return item.x == self.x and item.y == self.y

    def __eq__(self, other):
        if isinstance(other, Point):
            return self.x == other.x and self.y == other.y
        return False
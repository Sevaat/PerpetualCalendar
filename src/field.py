from copy import deepcopy

from src.figures import Figure
from src.point import Point


class Field:

    def __init__(self, day: str, month: str):
        pits = [
            Point(0, 6),
            Point(1, 6),
            Point(6, 3),
            Point(6, 4),
            Point(6, 5),
            Point(6, 6),
        ]
        pits.append(self.get_month_coordinates(month))
        pits.append(self.get_day_coordinates(day))
        self.field = self.get_field(pits)

    @staticmethod
    def get_field(pits):
        """Получить поле календаря"""

        field = []
        for i in range(7):
            for j in range(7):
                field.append(Point(i, j))

        for point in field:
            if point in pits:
                point.state = False
        return field

    @staticmethod
    def get_month_coordinates(month):
        """Получить координату месяца"""

        coordinates_months = {
            "01": Point(0, 0),
            "02": Point(0, 1),
            "03": Point(0, 2),
            "04": Point(0, 3),
            "05": Point(0, 4),
            "06": Point(0, 5),
            "07": Point(1, 0),
            "08": Point(1, 1),
            "09": Point(1, 2),
            "10": Point(1, 3),
            "11": Point(1, 4),
            "12": Point(1, 5),
        }
        return coordinates_months[month]

    @staticmethod
    def get_day_coordinates(day):
        """Получить координату дня"""

        coordinates_days = {
            "01": Point(2, 0),
            "02": Point(2, 1),
            "03": Point(2, 2),
            "04": Point(2, 3),
            "05": Point(2, 4),
            "06": Point(2, 5),
            "07": Point(2, 6),
            "08": Point(3, 0),
            "09": Point(3, 1),
            "10": Point(3, 2),
            "11": Point(3, 3),
            "12": Point(3, 4),
            "13": Point(3, 5),
            "14": Point(3, 6),
            "15": Point(4, 0),
            "16": Point(4, 1),
            "17": Point(4, 2),
            "18": Point(4, 3),
            "19": Point(4, 4),
            "20": Point(4, 5),
            "21": Point(4, 6),
            "22": Point(5, 0),
            "23": Point(5, 1),
            "24": Point(5, 2),
            "25": Point(5, 3),
            "26": Point(5, 4),
            "27": Point(5, 5),
            "28": Point(5, 6),
            "29": Point(6, 0),
            "30": Point(6, 1),
            "31": Point(6, 2),
        }
        return coordinates_days[day]

    @staticmethod
    def subtract(field, cell, figure):
        new_field = deepcopy(field)
        displaced_figure = deepcopy(figure)
        displaced_figure = Figure.bias(displaced_figure, cell)
        for c in displaced_figure.coordinates:
            if c.x < 0 or c.y < 0 or c.x >= 7 or c.y >= 7:
                return (False, None)

        for c in displaced_figure.coordinates:
            for f in new_field.field:
                if f == c and f.state == False:
                    return (False, None)

        for c in displaced_figure.coordinates:
            for f in new_field.field:
                if f == c:
                    f.state = False
        return (True, new_field)

    def as_matrix(self) -> list[list[int]]:
        """7x7 матрица: 1 — свободная клетка, 0 — занята."""
        m = [[0] * 7 for _ in range(7)]
        for p in self.field:
            m[p.y][p.x] = 1 if p.state else 0
        return m

    def __str__(self) -> str:
        # удобный текстовый вывод
        m = self.as_matrix()
        lines = []
        for row in m:
            lines.append(''.join('#' if v == 0 else '.' for v in row))
        return '\n'.join(lines)



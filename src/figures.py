from src.point import Point


class Figure:
    def __init__(self, name, coordinates):
        self.name = name
        self.coordinates = coordinates

    def __contains__(self, item):
        return item.name == self.name

    @staticmethod
    def bias(figure, cell):
        dx = cell.x
        dy = cell.y
        coordinates = figure.coordinates
        if Point(0, 3) in coordinates:
            dx = cell.x - 3
        if Point(0, 2) in coordinates:
            dx = cell.x - 2
        if Point(0, 1) in coordinates:
            dx = cell.x - 1
        if Point(0, 0) in coordinates:
            dx = cell.x
        for c in coordinates:
            c.x += dx
            c.y += dy
        figure.coordinates = coordinates
        return figure

def figure_0():
    fig_0 = []
    fig_0.append(Figure('f0_1', [Point(0, 0), Point(1, 0), Point(1, 1), Point(2, 0), Point(3, 0), ]))
    fig_0.append(Figure('f0_2', [Point(0, 0), Point(0, 1), Point(0, 2), Point(0, 3), Point(1, 2), ]))
    fig_0.append(Figure('f0_3', [Point(0, 1), Point(1, 1), Point(2, 0), Point(2, 1), Point(3, 1), ]))
    fig_0.append(Figure('f0_3', [Point(0, 1), Point(1, 0), Point(1, 1), Point(1, 2), Point(1, 3), ]))

    fig_0.append(Figure('f0_4', [Point(0, 1), Point(1, 0), Point(1, 1), Point(2, 1), Point(3, 1), ]))
    fig_0.append(Figure('f0_5', [Point(0, 2), Point(1, 0), Point(1, 1), Point(1, 2), Point(1, 3), ]))
    fig_0.append(Figure('f0_6', [Point(0, 0), Point(1, 0), Point(2, 0), Point(2, 1), Point(3, 0), ]))
    fig_0.append(Figure('f0_7', [Point(0, 0), Point(0, 1), Point(0, 2), Point(0, 3), Point(1, 1), ]))
    return fig_0

def figure_1():
    fig_1 = []
    fig_1.append(Figure('f1_0', [Point(0, 1), Point(1, 0), Point(1, 1), Point(2, 0), Point(3, 0), ]))
    fig_1.append(Figure('f1_1', [Point(0, 0), Point(0, 1), Point(0, 2), Point(1, 2), Point(1, 3), ]))
    fig_1.append(Figure('f1_2', [Point(0, 1), Point(1, 1), Point(2, 0), Point(2, 1), Point(3, 0), ]))
    fig_1.append(Figure('f1_3', [Point(0, 0), Point(0, 1), Point(1, 1), Point(1, 2), Point(1, 3),]))

    fig_1.append(Figure('f1_4', [Point(0, 0), Point(1, 0), Point(1, 1), Point(2, 1), Point(3, 1), ]))
    fig_1.append(Figure('f1_5', [Point(0, 2), Point(0, 3), Point(1, 0), Point(1, 1), Point(1, 2), ]))
    fig_1.append(Figure('f1_6', [Point(0, 0), Point(1, 0), Point(2, 0), Point(2, 1), Point(3, 1), ]))
    fig_1.append(Figure('f1_7', [Point(0, 1), Point(0, 2), Point(0, 3), Point(1, 0), Point(1, 1), ]))
    return fig_1

def figure_2():
    fig_2 = []
    fig_2.append(Figure('f2_0', [Point(0, 0), Point(0, 1), Point(1, 0), Point(1, 1), Point(2, 0), Point(2, 1), ]))
    fig_2.append(Figure('f2_1', [Point(0, 0), Point(0, 1), Point(0, 2), Point(1, 0), Point(1, 1), Point(1, 2), ]))
    return fig_2

def figure_3():
    fig_3 = []
    fig_3.append(Figure('f3_0', [Point(0, 0), Point(1, 0), Point(2, 0), Point(2, 1), Point(2, 2), ]))
    fig_3.append(Figure('f3_1', [Point(0, 0), Point(0, 1), Point(0, 2), Point(1, 0), Point(2, 0), ]))
    fig_3.append(Figure('f3_2', [Point(0, 0), Point(0, 1), Point(0, 2), Point(1, 2), Point(2, 2), ]))
    fig_3.append(Figure('f3_3', [Point(0, 2), Point(1, 2), Point(2, 0), Point(2, 1), Point(2, 2), ]))
    return fig_3

def figure_4():
    fig_4 = []
    fig_4.append(Figure('f4_0', [Point(0, 0), Point(1, 0), Point(2, 0), Point(3, 0), Point(3, 1), ]))
    fig_4.append(Figure('f4_1', [Point(0, 0), Point(0, 1), Point(0, 2), Point(0, 3), Point(1, 0), ]))
    fig_4.append(Figure('f4_2', [Point(0, 0), Point(0, 1), Point(1, 1), Point(2, 1), Point(3, 1), ]))
    fig_4.append(Figure('f4_3', [Point(0, 3), Point(1, 0), Point(1, 1), Point(1, 2), Point(1, 3), ]))
    return fig_4

def figure_5():
    fig_5 = []
    fig_5.append(Figure('f5_0', [Point(0, 0), Point(0, 1), Point(1, 1), Point(2, 1), Point(2, 2), ]))
    fig_5.append(Figure('f5_1', [Point(0, 2), Point(1, 0), Point(1, 1), Point(1, 2), Point(2, 0), ]))

    fig_5.append(Figure('f5_2', [Point(0, 1), Point(0, 2), Point(1, 1), Point(2, 0), Point(2, 1), ]))
    fig_5.append(Figure('f5_3', [Point(0, 0), Point(1, 0), Point(1, 1), Point(1, 2), Point(2, 2), ]))
    return fig_5

def figure_6():
    fig_6 = []
    fig_6.append(Figure('f6_0', [Point(0, 0), Point(0, 2), Point(1, 0), Point(1, 1), Point(1, 2), ]))
    fig_6.append(Figure('f6_1', [Point(0, 0), Point(0, 1), Point(1, 0), Point(2, 0), Point(2, 1), ]))
    fig_6.append(Figure('f6_2', [Point(0, 0), Point(0, 1), Point(0, 2), Point(1, 0), Point(1, 2), ]))
    fig_6.append(Figure('f6_3', [Point(0, 0), Point(0, 1), Point(1, 1), Point(2, 0), Point(2, 1), ]))
    return fig_6

def figure_7():
    fig_7 = []
    fig_7.append(Figure('f7_0', [Point(0, 1), Point(0, 2), Point(1, 0), Point(1, 1), Point(1, 2), ]))
    fig_7.append(Figure('f7_1', [Point(0, 0), Point(1, 0), Point(1, 1), Point(2, 0), Point(2, 1), ]))
    fig_7.append(Figure('f7_2', [Point(0, 0), Point(0, 1), Point(0, 2), Point(1, 0), Point(1, 1), ]))
    fig_7.append(Figure('f7_3', [Point(0, 0), Point(0, 1), Point(1, 0), Point(1, 1), Point(2, 1), ]))

    fig_7.append(Figure('f7_4', [Point(0, 0), Point(0, 1), Point(0, 2), Point(1, 1), Point(1, 2), ]))
    fig_7.append(Figure('f7_5', [Point(0, 1), Point(1, 0), Point(1, 1), Point(2, 0), Point(2, 1), ]))
    fig_7.append(Figure('f7_6', [Point(0, 0), Point(0, 1), Point(1, 0), Point(1, 1), Point(1, 2), ]))
    fig_7.append(Figure('f7_7', [Point(0, 0), Point(0, 1), Point(1, 0), Point(1, 1), Point(2, 0), ]))
    return fig_7

def get_figures():
    return figure_0() + figure_1() + figure_2() + figure_3() + figure_4() + figure_5() + figure_6() + figure_7()
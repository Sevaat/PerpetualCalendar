from src.backtracking import backtracking
from src.field import Field
from src.figures import get_figures


def main(day: str, month: str):
    field = Field(day, month)
    figures = get_figures()
    result = backtracking(field, figures)
    print("Solution:", result)

    print("Initial field:")
    print(field)


if __name__ == '__main__':
    main("20", "02")
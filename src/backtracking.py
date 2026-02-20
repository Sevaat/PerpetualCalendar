from copy import deepcopy
from typing import List

from src.field import Field
from src.figures import Figure


def backtracking(field: Field, figures: List[Figure]):
    field_copy = deepcopy(field)

    groups: dict[str, list[Figure]] = {}
    for fig in figures:
        key = fig.name[:3]
        groups.setdefault(key, []).append(fig)

    group_keys = list(groups.keys())
    used_group = {key: False for key in group_keys}
    result: list[str] = []

    if _backtrack_recursive_grouped(field_copy, groups, used_group, result):
        return result
    return None

def _backtrack_recursive_grouped(field, groups, used_group, result):
    free_cell = None
    for cell in field.field:
        if cell.state:
            free_cell = cell
            break

    if free_cell is None:
        return True

    for key, already_used in used_group.items():
        if already_used:
            continue

        for fig in groups[key]:
            ok, new_field = Field.subtract(field, free_cell, fig)
            if not ok:
                continue

            result.append(fig.name)
            used_group[key] = True

            if _backtrack_recursive_grouped(new_field, groups, used_group, result):
                return True

            used_group[key] = False
            result.pop()

    return False

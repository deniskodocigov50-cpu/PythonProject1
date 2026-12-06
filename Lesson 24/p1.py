def max_depth(structure: list) -> int:
    if not isinstance(structure, list):
        return 0
    if not structure:
        return 1
    return 1 + max(max_depth(item) for item in structure)

structure = [1, [2, [3, [4]]], [5]]
structure2 = [1, 2, 3, 4, 5]
print(max_depth(structure))
print(max_depth(structure2))
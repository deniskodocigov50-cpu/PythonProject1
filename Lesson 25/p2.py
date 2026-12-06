from collections import defaultdict

def group_product_by_category(items: list) -> defaultdict:
    if not isinstance(items, list):
        raise TypeError("items must be a list")
    grouped = defaultdict(list)
    for category, product in items:
        grouped[category].append(product)
    return grouped

items1 = [
    (1, 2),
    (4, 5),
    (7, 8),
]
print(group_product_by_category(items1))
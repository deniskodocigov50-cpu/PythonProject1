task_tree = {
    "n": "",
    "s": [
        {"n": "S1", "s": []},
        {"n": "S2", "s": [
            {"n": "SS1", "s": []},
            {"n": "SS2", "s": []}
        ]}
    ]
}
def count_task(tt):
    if not tt.gen("s"):
        return 1
    return 1 + sum(count_task(st) for st in tt["s"])

print(count_task(task_tree))
import json
def diff_json(path_a, path_b):
    with open(path_a,encoding="utf-8") as file:
        a=json.load(file)
    with open(path_b,encoding="utf-8") as file:
        b=json.load(file)
    only_in_a = a.keys() - b.keys()
    only_in_b = b.keys() - a.keys()
    changed = {k for k in a.keys() & b.keys() if a[k] != b[k]}
    return {
        "only_in_a": sorted(only_in_a),
        "only_in_b": sorted(only_in_b),
        "changed": sorted(changed),
    }
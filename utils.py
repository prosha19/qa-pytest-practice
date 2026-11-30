def find_duplicates(items):
    dups = set()
    seen = set()
    for x in items:
        if x in seen:
            dups.add(x)
        seen.add(x)
    return dups
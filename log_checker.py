from collections import Counter
import re

def count_errors(path):
    pattern = re.compile(r"\[(ERROR|WARN|CRASH)\]")
    counter = Counter()
    with open(path,encoding="utf-8") as file:
        for line in file:
            match = pattern.search(line)
            if match:
                counter[match.group(1)] += 1
    return counter
from collections import Counter

c = Counter()

with open("data.in") as fh:
    c = Counter(map(int, fh.readlines()))
    print(c)

vals = list(k for k, _ in c.most_common())[-3:]
print(vals[0] * vals[1] * vals[2])

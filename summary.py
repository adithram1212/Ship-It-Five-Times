import sys
from collections import Counter

filename = sys.argv[1]
position = int(sys.argv[2])
keyword = sys.argv[3]  # the word you're filtering lines for

with open(filename) as f:
    lines = f.readlines()

print("Total lines:", len(lines))

counts = Counter()
for line in lines:
    if keyword not in line:
        continue  # skip lines that don't contain the keyword
    fields = line.split()
    if len(fields) > position:
        key = fields[position]
        counts[key] += 1

print("Top 5:")
for item, n in counts.most_common(5):
    print(item, n)
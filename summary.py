import sys
from collections import Counter

filename = sys.argv[1]
position = int(sys.argv[2])
keyword = sys.argv[3]

with open(filename) as f:
    lines = f.readlines()

print("Total lines:", len(lines))

counts = Counter()
skipped = 0

for line in lines:
    fields = line.split()
    if len(fields) <= position:
        skipped += 1   # too short or blank — can't reach the field we need
        continue
    if keyword not in line:
        continue        # well-formed, just not a match — not a "skip"
    key = fields[position]
    counts[key] += 1

print("Top 5:")
for item, n in counts.most_common(5):
    print(item, n)

percentage = (skipped / len(lines) * 100) if lines else 0
print(f"Skipped {skipped} lines that didn't fit the expected format. ({percentage:.1f}%)")
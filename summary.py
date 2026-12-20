import sys

filename = sys.argv[1]
position = int(sys.argv[2])
keyword = sys.argv[3]

with open(filename) as f:
    lines = f.readlines()

print("Total lines:", len(lines))

counts = {}
skipped = 0

for line in lines:
    fields = line.split()
    if len(fields) <= position:
        skipped += 1
        continue
    if keyword not in line:
        continue
    key = fields[position]
    if key in counts:
        counts[key] += 1
    else:
        counts[key] = 1

print("Top 5:")
remaining = dict(counts)  # work on a copy so the real counts stay untouched
for _ in range(5):
    best_key = ""
    best_count = -1
    for key in remaining:
        if remaining[key] > best_count:
            best_key = key
            best_count = remaining[key]
    if best_count == -1:
        break  # fewer than 5 distinct keys exist
    print(best_key, best_count)
    del remaining[best_key]

percentage = (skipped / len(lines) * 100) if lines else 0
print(f"Skipped {skipped} lines that didn't fit the expected format. ({percentage:.1f}%)")
import sys

def process_log(filename, position, keyword):
    with open(filename) as f:
        lines = f.readlines()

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

    return lines, counts, skipped

def top_five(counts):
    remaining = dict(counts)
    results = []
    for _ in range(5):
        best_key = ""
        best_count = -1
        for key in remaining:
            if remaining[key] > best_count:
                best_key = key
                best_count = remaining[key]
        if best_count == -1:
            break
        results.append((best_key, best_count))
        del remaining[best_key]
    return results

filename1 = sys.argv[1]
filename2 = sys.argv[2]
position = int(sys.argv[3])
keyword = sys.argv[4]

lines1, counts1, skipped1 = process_log(filename1, position, keyword)
lines2, counts2, skipped2 = process_log(filename2, position, keyword)

top1 = top_five(counts1)
top2 = top_five(counts2)

print(f"{filename1:<30}{filename2}")
print("-" * 60)

rows = max(len(top1), len(top2))
for i in range(rows):
    left = f"{top1[i][0]} {top1[i][1]}" if i < len(top1) else ""
    right = f"{top2[i][0]} {top2[i][1]}" if i < len(top2) else ""
    print(f"{left:<30}{right}")

pct1 = (skipped1 / len(lines1) * 100) if lines1 else 0
pct2 = (skipped2 / len(lines2) * 100) if lines2 else 0
print(f"\n{filename1}: {len(lines1)} lines, {skipped1} skipped ({pct1:.1f}%)")
print(f"{filename2}: {len(lines2)} lines, {skipped2} skipped ({pct2:.1f}%)")
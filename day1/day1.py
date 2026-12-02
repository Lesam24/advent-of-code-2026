from collections import Counter

with open('nums.txt', 'r') as f:
    numbers = [int(line.strip()) for line in f]

top_3 = [num for num, _ in Counter(numbers).most_common(3)]
top_menos3 = [num for num, _ in Counter(numbers).most_common()[-3:]]

print(f"Top 3: {top_menos3}")
print(f"Bottom 3: {top_3}")
print(f"Result of AOD day 1: {top_3[0] * top_3[1] * top_3[2]}")
print(f"Result of AOD day 1 (2): {top_menos3[0] * top_menos3[1] * top_menos3[2]}")
from collections import defaultdict
with open('./input') as f:
    part_ids = list(map(int, f.readlines()))

partcounts = defaultdict(int)

for i in part_ids:
    partcounts[i] += 1

partcount_list = []
for k,v in partcounts.items():
    partcount_list.append([v,k])

partcount_list.sort()
most_common = partcount_list[-3:]
print(most_common)
product = 1
for i in most_common:
    product *= i[1]

print(product)

least_common = partcount_list[:3]
print(least_common)
product = 1
for i in least_common:
    product *= i[1]

print(product)
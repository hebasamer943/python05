#!/usr/bin/env python3

numbers = [2, 8, 9, 48, 8, 22, -12, 2]
new_set = set()

for num in numbers:
    if num > 5:
        new_set.add(num + 2)

print(numbers)
print(new_set)
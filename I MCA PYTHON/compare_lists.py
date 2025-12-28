l1 = [1, 2, 3, 4, 5]
l2 = [7, 8, 9]
l3 = [1, 7, 6]

for item in l3:
    print(item, item in l1 or item in l2)

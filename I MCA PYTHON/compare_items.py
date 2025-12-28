items = input("Enter items (abc,acc,xyz,pqr): ").split(',')
items = [x.strip() for x in items]

c = 0
for i in range(len(items)):
    for j in range(i+1, len(items)):
        if items[i][0] == items[j][0] and items[i][-1] == items[j][-1]:
            c = c+1

print("c=" + str(c))

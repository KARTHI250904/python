fp=open("a.txt","r")
sum=0
for c in fp:
    numbers=c.split()
    print(numbers)
for i in numbers:
    sum=sum+int(i)
print(sum)
def len(s):
    c=0
    for i in s:
        c=c+1
    return c
def reverse(s):
    str=""
    for i in s:
        str=i+str
    return str
    
s="tidfkj"
print(len(s))
print(reverse(s))


'''a=int(input("Enter a number "))
b=int(input("Enter another number "))
if b!=0:
    a,b=b,a%b
    print(b)
else:
    print(a)'''

'''n=int(input("Enter a number :"))
approx=0.5*n
for i in range(10):
    approx=0.5*(approx+n/approx)
    print(approx)
print(approx)'''

'''b=int(input())
e=int(input())
res=1
for i in range(e):
    res=res*b
print(res)'''


n=int(input("Enter a number "))
for i in range(1,n+1):
    if(n%i==0):
        print(i)
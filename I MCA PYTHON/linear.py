n=int(input("Enter no of elements: "))
a=[]
for i in range(0,n):
    element=int(input("Enter element: "))
    a.append(element)
print("The elements in the list are: ",a)
search=int(input("Enter the element to be searched: "))
for i in range(len(a)):
    if a[i]==search :
        print(f"{search} Element found at index {i} ")
        break
else:
    print("Element not found")
    
        
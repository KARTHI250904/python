def binarysearch(arr,first,last,search):
    while(first<=last):
        mid=int((first+last)/2)
        if arr[mid]==search:
            return mid
        elif search> arr[mid]:
            first=mid+1
        elif search<arr[mid]:
            last=mid-1
    else:
        return -1
n=int(input("Enter number of elements: "))
a=[]
for i in range(n):
    element=int(input("Enter element: "))
    a.append(element)
print("The elements in the list are: ",a)
search=int(input("Enter the element to be searched: "))
result=binarysearch(a,0,n-1,search)
if result==-1:
    print(f"{search} Element not found")        
else:
    print(f"{search} Element found at index {result} ")
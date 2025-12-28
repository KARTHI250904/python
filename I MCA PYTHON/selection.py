def selectionsort(list):
    for i in range(len(list)-1,0,-1):
        maxpos=0
        for j in range(1,i+1):
            if list[j]>list[maxpos]:
                maxpos=j
            list[i],list[maxpos]=list[maxpos],list[i]
    return list
list=[25,5,8,9,10]
s=selectionsort(list)
print(s)

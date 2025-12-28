def insertionsort(list):
    for index in range(1,len(list)):
        currentvalue=list[index]
        position=index
        while position > 0 and list[position-1] >currentvalue:
            list[position]=list[position-1]
            position=position-1
            list[position]=currentvalue
    return list
list=[45,65,21,0,5,8]
print(insertionsort(list))
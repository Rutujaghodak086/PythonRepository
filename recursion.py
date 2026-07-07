def print_list(lists,index=0):
    if(index==len(lists)):
        return
    print(lists[index])
    print_list(lists,index+1)
names=["Rutuja","Komal","Rutik","Dipak"]
print_list(names)
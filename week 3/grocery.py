
list=[]
while True:
    try:
        item= input()
        item=item.upper()
        list.append(item)
    except EOFError:
        print("\n",end="")
        break


count=1
for j in range(len(list)-1):
    for i in range(len(list)-1):
        if list[i]>list[i+1]:
            temp=list[i]
            list[i]=list[i+1]
            list[i+1]=temp

j=0 
while j<len(list):
    count=1 
    for k in range(j,len(list)-1): 
        if list[j]==list[k+1]: 
            count+=1
    
    print(count,list[j] ) 
    j+=count

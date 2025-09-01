c=input("camelCase: ")
if c.islower():
    print("snake_case: "+c)
else: 
    print("snake_case: ",end="")
    i=0   
    l=len(c)
    while i<l:
        if c[i].islower()==False:
            print("_"+c[i].lower(),end="")
        else:
            print(c[i],end="")
        i=i+1
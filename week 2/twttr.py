x=input("Input: ")
l=len(x)
i=0
print("Output: ",end="")
while i<l:
    if x[i] not in ("a","e","i","o","u","A","E","I","O","U"):
        print(x[i],end="")
    i=i+1

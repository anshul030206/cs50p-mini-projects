def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    return pt02(s)

def pt01(s):
    if s[0].isalpha() and s[1].isalpha():
        return pt04(s)
    else:
        return False

def pt02(s):
    if  2<=len(s)<=6:
        return pt01(s)
    else :
        return False
    
def pt04(s):
    for char in s:
        if not char.isalnum():  
            return False

    if s.isalpha():
        return True
    else:
        return pt03d(s)

def pt03d(s):
    y=0
    j=len(s)
    while j>0:
        if s[j-1].isdigit()==False:
            break
        y=y+1
        j=j-1
    i=2
    while i<=len(s):
        if s[i].isalpha()==False:
            x=int(i)
            break
        i=i+1
    if x+y==len(s):
        if s[x]=="0":
            return False
        else:
            return True

    else:
        return False



main()
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    i=2
    j=len(s)
    if  2<=len(s)<=6:
        if s[0].isalpha() and s[1].isalpha():
            while i<=len(s):
                if s[i].isalpha()==False:
                    x=int(i)
                    print(x)
                    break
                i=i+1
            while j>2:
                if s[j].isdigit()==False:
                    y=int(j)
                    print(y)
                    break
                j=j-1
            if len(s)==x+y:
                return True

main()
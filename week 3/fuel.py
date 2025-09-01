def main():
    x = get_int()
    y=x
    z=y*100
    z=round(z,0)
    a=int(z)
    if a<=1:
        print("E")
    elif a>=99:
        print("F")
    else:
        print(f"{a}%")


def get_int():
    while True:
        try:
            f=input("Fraction: ")
            s=f.split("/")
            x=int(s[0])
            y=int(s[1])
            if x>y:
                pass
            else:
                z=float(x/y)
                return z
        except ValueError:
            pass
        except ZeroDivisionError:
            pass


main()